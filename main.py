import sys
from python_simulation.simulator import run_simulation_engine, generate_analytical_report_plots

def main():
    print("======================================================================")
    print("   IoT-BASED AIR QUALITY & POLLUTION MONITORING MAIN CONTROL PANELS   ")
    print("======================================================================\n")
    
    # Trigger 4 standard operational testing loops by default
    run_simulation_engine(cycles=4)
    generate_analytical_report_plots()
    
    print("\n[COMPLETE] Standard automation execution loops finished successfully.")
    print("[INFO] Review logged entries inside 'data/' and visual assets in 'outputs/'.")

if __name__ == "__main__":
    main()