import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# --- Page Config ---
st.set_page_config(layout="wide", page_title="Related Rates Master / المعدلات الزمنية المرتبطة")

# --- Custom CSS for Bilingual & LTR Math ---
st.markdown("""
<style>
    .main-title { font-size: 3em; color: #1E3A8A; text-align: center; margin-bottom: 20px; }
    .sub-header { color: #059669; font-weight: bold; font-size: 1.2em; margin-top: 10px; }
    
    /* RTL Container for Arabic Text */
    .rtl-text { direction: rtl; text-align: right; font-family: 'Segoe UI', Tahoma, sans-serif; font-size: 1.1em; }
    
    /* Force LTR for Math even inside RTL blocks is handled by Streamlit's LaTeX engine naturally, 
       but we ensure specific containers align correctly */
    .math-container { direction: ltr; text-align: left; background-color: #f8f9fa; padding: 10px; border-radius: 5px; }
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] { background-color: #f0f2f6; }
</style>
""", unsafe_allow_html=True)

# --- Header ---
st.markdown('<div class="main-title">⏱️ Related Rates Applications<br>تطبيقات المعدلات الزمنية المرتبطة</div>', unsafe_allow_html=True)

# --- Sidebar Navigation ---
st.sidebar.header("📂 Select Problem / اختر المسألة")
problem_type = st.sidebar.radio(
    "Choose Category / اختر التصنيف:",
    ["1. Expanding Circles (Oil/Fire/Infection)", 
     "2. Pythagorean Theorem (Ladder/Boat/Plane)", 
     "3. Similar Triangles (Shadow)", 
     "4. Cone Volume (Sand Pile)"]
)

# --- Helper Function for Bilingual Step ---
def show_step(title_en, title_ar, text_en, text_ar, latex=None):
    st.markdown("---")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown(f"**{title_en}**")
        st.markdown(text_en)
    with c2:
        st.markdown(f"<div class='rtl-text'><strong>{title_ar}</strong></div>", unsafe_allow_html=True)
        st.markdown(f"<div class='rtl-text'>{text_ar}</div>", unsafe_allow_html=True)
    
    if latex:
        st.latex(latex)

# ==============================================================================
# MODULE 1: CIRCLES & CYLINDERS (Oil Spills, Fire, Infection)
# ==============================================================================
if "1. Expanding Circles" in problem_type:
    st.subheader("🛢️ Oil Spills, Fires & Infection Areas (Images 1, 2, 3, 4, 6)")
    
    scenario = st.selectbox("Scenario / السيناريو", 
                            ["Oil Spill (Volume & Radius)", "Forest Fire/Infection (Area & Radius)"])

    col_input, col_vis = st.columns([1, 1.5])
    
    with col_input:
        st.info("🔢 **Given Data / المعطيات:**")
        if scenario == "Oil Spill (Volume & Radius)":
            dv_dt = st.number_input("Rate of Flow (dV/dt) [gal/min]:", value=120.0)
            thickness_inch = st.number_input("Thickness (h) [inch]:", value=0.25) # 1/4 inch
            target_r = st.number_input("At Radius (r) [ft]:", value=100.0)
            
            # Unit Conversion Logic
            h_ft = thickness_inch / 12.0
            dv_dt_ft3 = dv_dt / 7.5  # 1 ft^3 = 7.5 gallons
            
            # Math
            # V = pi * r^2 * h
            # dV/dt = pi * h * 2r * dr/dt
            # dr/dt = (dV/dt) / (2 * pi * r * h)
            dr_dt = dv_dt_ft3 / (2 * np.pi * target_r * h_ft)
            
            latex_eq = r"V = \pi r^2 h \Rightarrow \frac{dV}{dt} = 2\pi r h \frac{dr}{dt}"
            latex_sol = rf"\frac{{dr}}{{dt}} = \frac{{{dv_dt/7.5:.2f}}}{{2\pi ({target_r})({thickness_inch}/12)}} \approx {dr_dt:.5f} \text{{ ft/min}}"

        else: # Area based (Fire / Infection)
            dr_dt_in = st.number_input("Rate of Radius (dr/dt):", value=5.0)
            target_r = st.number_input("At Radius (r):", value=200.0)
            
            # A = pi * r^2
            # dA/dt = 2 * pi * r * dr/dt
            da_dt = 2 * np.pi * target_r * dr_dt_in
            
            latex_eq = r"A = \pi r^2 \Rightarrow \frac{dA}{dt} = 2\pi r \frac{dr}{dt}"
            latex_sol = rf"\frac{{dA}}{{dt}} = 2\pi ({target_r})({dr_dt_in}) \approx {da_dt:.2f} \text{{ unit}}^2/\text{{time}}"

    with col_vis:
        fig, ax = plt.subplots(figsize=(4, 4))
        circle = plt.Circle((0, 0), target_r, color='teal', alpha=0.3, label='Current Size')
        ax.add_patch(circle)
        ax.set_xlim(-target_r*1.5, target_r*1.5)
        ax.set_ylim(-target_r*1.5, target_r*1.5)
        ax.set_aspect('equal')
        ax.arrow(0, 0, target_r, 0, head_width=target_r*0.1, color='red', length_includes_head=True)
        ax.text(target_r/2, target_r*0.1, f"r = {target_r}", color='red', fontsize=12)
        ax.set_title(f"Expanding Circle\nRate: {latex_sol.split('approx')[-1].split('text')[0]}", fontsize=10)
        st.pyplot(fig)

    # --- Solution Steps ---
    st.markdown("### 📝 Step-by-Step Solution / خطوات الحل")
    
    show_step(
        "1. Identify the Geometry", "1. تحديد الشكل الهندسي",
        f"The shape is a {('Cylinder (Oil)' if 'Oil' in scenario else 'Circle (Fire/Infection)')}.",
        f"الشكل الهندسي هو {('أسطوانة (تسرب نفط)' if 'Oil' in scenario else 'دائرة (حريق/إصابة)')}."
    )
    
    show_step(
        "2. Set up the Equation", "2. كتابة المعادلة",
        "We relate the variables using the geometric formula:",
        "نربط المتغيرات باستخدام القانون الهندسي:",
        latex_eq.split(r"\Rightarrow")[0]
    )
    
    show_step(
        "3. Differentiate with respect to time (t)", "3. الاشتقاق بالنسبة للزمن (t)",
        "Use the Chain Rule (Implicit Differentiation):",
        "باستخدام قاعدة السلسلة (الاشتقاق الضمني):",
        latex_eq
    )
    
    show_step(
        "4. Substitute and Solve", "4. التعويض وإيجاد الناتج",
        "Plug in the known values and solve for the unknown rate.",
        "عوض بالقيم المعلومة لإيجاد المعدل المجهول.",
        latex_sol
    )

# ==============================================================================
# MODULE 2: PYTHAGOREAN (Ladder, Boat, Plane)
# ==============================================================================
elif "2. Pythagorean Theorem" in problem_type:
    st.subheader("📐 Right Triangles: Ladder, Boat, Plane (Images 3, 4, 5)")
    
    mode = st.selectbox("Select Problem / اختر المسألة", ["Ladder Leaning", "Boat & Dock", "Plane & Radar"])
    
    col_input, col_vis = st.columns([1, 1.5])
    
    with col_input:
        if mode == "Ladder Leaning":
            hypotenuse = st.number_input("Ladder Length (L) [ft]:", value=10.0)
            dx_dt = st.number_input("Pull Rate (dx/dt) [ft/s]:", value=3.0)
            x_val = st.number_input("Base Distance (x) [ft]:", value=6.0)
            
            # y = sqrt(L^2 - x^2)
            y_val = np.sqrt(hypotenuse**2 - x_val**2)
            # x^2 + y^2 = L^2 => 2x dx/dt + 2y dy/dt = 0
            # dy/dt = -(x * dx/dt) / y
            dy_dt = -(x_val * dx_dt) / y_val
            
            eq_str = r"x^2 + y^2 = L^2"
            deriv_str = r"2x \frac{dx}{dt} + 2y \frac{dy}{dt} = 0 \Rightarrow \frac{dy}{dt} = -\frac{x}{y}\frac{dx}{dt}"
            res_str = rf"\frac{{dy}}{{dt}} = -\frac{{{x_val}}}{{{y_val:.2f}}}({dx_dt}) = {dy_dt:.2f} \text{{ ft/s}}"

        elif mode == "Boat & Dock":
            dock_h = st.number_input("Dock Height (h) [ft]:", value=6.0)
            dz_dt = st.number_input("Rope Pull Rate (dz/dt) [ft/s]:", value=-2.0) # Negative because rope shrinks
            dist_x = st.number_input("Distance from Dock (x) [ft]:", value=20.0)
            
            # x^2 + h^2 = z^2 (z is rope)
            rope_z = np.sqrt(dist_x**2 + dock_h**2)
            # 2x dx/dt = 2z dz/dt => dx/dt = (z * dz/dt) / x
            dx_dt = (rope_z * dz_dt) / dist_x
            
            eq_str = r"x^2 + h^2 = z^2"
            deriv_str = r"2x \frac{dx}{dt} = 2z \frac{dz}{dt} \Rightarrow \frac{dx}{dt} = \frac{z}{x}\frac{dz}{dt}"
            res_str = rf"\frac{{dx}}{{dt}} = \frac{{{rope_z:.2f}}}{{{dist_x}}}({dz_dt}) = {dx_dt:.2f} \text{{ ft/s}}"

        elif mode == "Plane & Radar":
            alt_h = st.number_input("Altitude (h) [mile]:", value=4.0)
            ds_dt = st.number_input("Radar Rate (ds/dt) [mph]:", value=-240.0)
            x_dist = st.number_input("Horizontal Dist (x) [mile]:", value=40.0)
            
            # x^2 + h^2 = s^2
            s_val = np.sqrt(x_dist**2 + alt_h**2)
            # 2x dx/dt = 2s ds/dt
            dx_dt = (s_val * ds_dt) / x_dist
            
            eq_str = r"x^2 + h^2 = s^2"
            deriv_str = r"2x \frac{dx}{dt} = 2s \frac{ds}{dt} \Rightarrow \frac{dx}{dt} = \frac{s}{x}\frac{ds}{dt}"
            res_str = rf"\frac{{dx}}{{dt}} = \frac{{{s_val:.2f}}}{{{x_dist}}}({ds_dt}) = {dx_dt:.2f} \text{{ mph}}"

    with col_vis:
        fig, ax = plt.subplots(figsize=(5, 4))
        if mode == "Ladder Leaning":
            ax.plot([0, x_val], [y_val, 0], 'b-', linewidth=4, label='Ladder') # Ladder
            ax.plot([0, 0], [0, y_val], 'k--', label='Wall')
            ax.plot([0, x_val], [0, 0], 'k-', label='Ground')
            ax.text(x_val/2, -1, f"dx/dt={dx_dt}", color='green')
            ax.text(-1, y_val/2, f"dy/dt=?", color='red')
            
        elif mode == "Boat & Dock":
            ax.plot([0, dist_x], [dock_h, 0], 'brown', linestyle='--', linewidth=2, label='Rope (z)')
            ax.plot([0, 0], [0, dock_h], 'k-', linewidth=4, label='Dock')
            ax.plot([0, dist_x], [0, 0], 'blue', linewidth=2, label='Water')
            ax.plot(dist_x, 0, 'go', markersize=10, label='Boat')
            
        elif mode == "Plane & Radar":
            ax.plot([0, x_dist], [alt_h, alt_h], 'b--', label='Flight Path')
            ax.plot([0, x_dist], [0, alt_h], 'r-', label='Radar Line (s)')
            ax.plot([0, 0], [0, alt_h], 'k-', label='Ground Distance')
            ax.plot(x_dist, alt_h, 'k>', markersize=10, label='Plane')
            
        ax.legend()
        ax.set_aspect('equal')
        ax.set_title(mode)
        st.pyplot(fig)

    # --- Solution ---
    st.markdown("### 📝 Step-by-Step Solution / خطوات الحل")
    show_step("1. Relationship", "1. العلاقة الرياضية", 
              "This is a Right Triangle problem. Use Pythagorean Theorem.", 
              "هذه مسألة مثلث قائم الزاوية. نستخدم نظرية فيثاغورس.", eq_str)
    
    show_step("2. Implicit Differentiation", "2. الاشتقاق الضمني", 
              "Differentiate both sides with respect to t.", 
              "اشتق الطرفين بالنسبة للزمن t.", deriv_str)
              
    show_step("3. Solve", "3. الحل النهائي", 
              f"Substitute known values. (Result: {res_str.split('=')[-1]})", 
              "عوض بالقيم المعلومة.", res_str)

# ==============================================================================
# MODULE 3: SIMILAR TRIANGLES (Shadow)
# ==============================================================================
elif "3. Similar Triangles" in problem_type:
    st.subheader("🚶‍♂️ Shadow Problem (Image 4)")
    
    col1, col2 = st.columns(2)
    with col1:
        H_lamp = st.number_input("Lamp Height (H) [ft]:", value=18.0)
        h_man = st.number_input("Person Height (h) [ft]:", value=6.0)
        dx_dt = st.number_input("Walking Speed (dx/dt) [ft/s]:", value=2.0)
        
        # Math: Similar Triangles
        # (x + s) / H = s / h
        # h(x + s) = Hs  => hx + hs = Hs => hx = s(H - h)
        # s = (h / (H - h)) * x
        # ds/dt = (h / (H - h)) * dx_dt
        
        factor = h_man / (H_lamp - h_man)
        ds_dt = factor * dx_dt
        
        eq_str = r"\frac{x + s}{H} = \frac{s}{h} \Rightarrow s = \frac{h}{H-h} x"
        res_str = rf"\frac{{ds}}{{dt}} = \frac{{{h_man}}}{{{H_lamp} - {h_man}}} ({dx_dt}) = {ds_dt:.2f} \text{{ ft/s}}"

    with col2:
        # Visualization
        x_pos = 12 # arbitrary for visual
        s_len = factor * x_pos
        
        fig, ax = plt.subplots()
        ax.plot([0, 0], [0, H_lamp], 'y-', linewidth=4, label='Lamp') # Lamp
        ax.plot([x_pos, x_pos], [0, h_man], 'k-', linewidth=3, label='Person') # Person
        ax.plot([0, x_pos+s_len], [H_lamp, 0], 'y--', alpha=0.5, label='Light Ray') # Light ray
        ax.plot([x_pos, x_pos+s_len], [0, 0], 'gray', linewidth=5, label='Shadow') # Shadow
        ax.set_ylim(0, H_lamp + 2)
        ax.legend()
        st.pyplot(fig)

    st.markdown("### 📝 Solution / الحل")
    show_step("1. Similar Triangles", "1. تشابه المثلثات", 
              "Big triangle (Lamp) is similar to small triangle (Person/Shadow).", 
              "المثلث الكبير (المصباح) يشابه المثلث الصغير (الشخص والظل).", eq_str)
    
    show_step("2. Differentiate", "2. الاشتقاق", 
              "Since H and h are constants, the relationship between rates is linear.", 
              "بما أن أطوال المصباح والشخص ثوابت، العلاقة بين المعدلات خطية.", 
              rf"\frac{{ds}}{{dt}} = \frac{{h}}{{H-h}} \frac{{dx}}{{dt}}")
    
    st.success(f"**Shadow Growth Rate (معدل زيادة الظل):** ${ds_dt:.2f} \ ft/s$")

# ==============================================================================
# MODULE 4: CONE (Sand Pile)
# ==============================================================================
elif "4. Cone Volume" in problem_type:
    st.subheader("⏳ Sand Pile / Cone Problem (Image 5)")
    
    dv_dt = st.number_input("Sand Pour Rate (dV/dt) [m^3/s]:", value=5.0)
    current_h = st.number_input("Current Height (h) [m]:", value=2.0)
    
    st.info("Condition: Height equals Diameter ($h = 2r \Rightarrow r = h/2$)")
    
    # V = (1/3) pi r^2 h
    # Substitute r = h/2: V = (1/3) pi (h/2)^2 h = (pi/12) h^3
    # dV/dt = (pi/12) * 3h^2 * dh/dt = (pi/4) h^2 * dh/dt
    # dh/dt = (dV/dt) / ((pi/4) * h^2)
    
    dh_dt = dv_dt / ((np.pi / 4) * current_h**2)
    
    eq_str = r"V = \frac{1}{3}\pi r^2 h, \quad r = \frac{h}{2} \Rightarrow V = \frac{\pi}{12} h^3"
    deriv_str = r"\frac{dV}{dt} = \frac{\pi}{4} h^2 \frac{dh}{dt}"
    res_str = rf"\frac{{dh}}{{dt}} = \frac{{{dv_dt}}}{{\frac{{\pi}}{{4}} ({current_h})^2}} = {dh_dt:.4f} \text{{ m/s}}"
    
    st.markdown("### 📝 Solution Steps / خطوات الحل")
    show_step("1. Geometry Formula", "1. قانون الحجم",
              "Volume of a cone. Eliminate 'r' because we want rate of 'h'.",
              "حجم المخروط. نتخلص من 'r' لأننا نريد معدل تغير 'h'.", eq_str)
              
    show_step("2. Differentiate", "2. الاشتقاق",
              "Differentiate V with respect to t.",
              "اشتق معادلة الحجم بالنسبة للزمن.", deriv_str)
              
    st.success(f"**Rate of height increase (معدل زيادة الارتفاع):** ${dh_dt:.4f} \ m/s$")