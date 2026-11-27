from modules.cpu_scheduling import run_cpu_menu
from modules.memory_management import run_memory_menu
from modules.deadlock import run_deadlock_menu
from modules.disk_scheduling import run_disk_menu
from reporting.benchmark import run_analysis
from utils.logger import configure_logger


def main():
    logger = configure_logger()
    logger.info('OS Resource Management Simulator started')
    while True:
        print("\n" + "=" * 48)
        print("      OS RESOURCE MANAGEMENT SIMULATOR")
        print("=" * 48)
        print("1. CPU Scheduling")
        print("2. Memory Management")
        print("3. Deadlock Management")
        print("4. Disk Scheduling")
        print("5. Performance Analysis and Comparison")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            run_cpu_menu()
        elif choice == "2":
            run_memory_menu()
        elif choice == "3":
            run_deadlock_menu()
        elif choice == "4":
            run_disk_menu()
        elif choice == "5":
            try:
                run_analysis()
            except Exception as exc:
                print(f"Analysis could not be completed: {exc}")
        elif choice == "6":
            logger.info("User exited the simulator")
            print("Exiting simulator. Goodbye!")
            break
        else:
            logger.warning("Invalid main-menu choice: %s", choice)
            print("Invalid choice. Enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
