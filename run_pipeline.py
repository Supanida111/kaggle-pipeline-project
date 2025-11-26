import subprocess
import sys

def run_command(command):
    print(f"\n🚀 Running: {command}")
    result = subprocess.run([sys.executable, command])

    if result.returncode != 0:
        print(f"❌ ERROR while running {command}")
        sys.exit(1)
    else:
        print(f"✅ Completed: {command}")

def main():
    print("===========================================")
    print("     🛠 Running Full ETL Data Pipeline")
    print("===========================================\n")

    # 1. Ingest
    run_command("ingest.py")

    # 2. Transform
    run_command("transform.py")

    # 3. Publish (Google Sheets)
    run_command("publish.py")

    print("\n🎉 ALL STEPS COMPLETED SUCCESSFULLY!")
    print("Data is ready in Google Sheets → Build Dashboard Now!")

if __name__ == "__main__":
    main()
