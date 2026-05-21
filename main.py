# ── Animation 2: All 4 sensors — rolling 60-minute window ─
    fig, ax = plt.subplots(figsize=(10, 5))
    colors  = ["#E91E63", "#9C27B0", "#FF9800", "#4CAF50"]
    sensors = ["sensor_1_temp_C", "sensor_2_temp_C",
               "sensor_3_temp_C", "sensor_4_temp_C"]
    lines   = [ax.plot([], [], color=c, label=f"Sensor {i+1}", linewidth=1.5)[0]
               for i, c in enumerate(colors)]
    ax.set_xlim(0, 60)
    all_vals = df_anim[sensors].values.flatten()
    ax.set_ylim(all_vals.min() - 0.3, all_vals.max() + 0.3)
    ax.set_title("All 4 Sensors — Rolling 60-Minute Window — July 1, 2025")
    ax.set_xlabel("Minutes in Window")
    ax.set_ylabel("Temperature (°C)")
    ax.legend(loc="upper right", fontsize=8)

    window = 60   # show the last 60 data-points at a time

    def update2(frame):
        start = max(0, frame - window)
        for i, (line, col) in enumerate(zip(lines, sensors)):
            y_data = df_anim[col].values[start:frame]
            x_data = range(len(y_data))
            line.set_data(x_data, y_data)
        return lines

    ani2 = animation.FuncAnimation(
        fig, update2, frames=range(1, len(df_anim) + 1),
        interval=60, blit=False
    )
    ani2.save("outputs/animation_all_sensors_rolling.gif", writer="pillow", fps=18)
    plt.close()
    print("[✔] Saved  →  outputs/animation_all_sensors_rolling.gif")


# ==============================================================
# STEP 7 ── MAIN  (runs everything in order)
# ==============================================================

def main():
    import os
    os.makedirs("outputs", exist_ok=True)   # create outputs/ folder if needed

    print("\n" + "="*60)
    print("  BIO-03 | Wearable Thermal Calibration Pipeline")
    print("="*60 + "\n")

    # ── Run each step in order ────────────────────────────────
    raw_df      = load_data("data/dataset_original.csv")     # Step 1
    filtered_df = apply_unique_filter(raw_df)                # Step 2
    clean_df    = clean_data(filtered_df)                    # Step 3
    results     = analyze_data(clean_df)                     # Step 4
    plot_static(clean_df)                                    # Step 5
    plot_animated(clean_df)                                  # Step 6

    print("\n[✔] ALL DONE! Check the outputs/ folder for your graphs.")


# Run the program
if __name__ == "__main__":
    main()