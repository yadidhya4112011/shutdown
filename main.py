# This program is to check if the user give permission to shutdown

def shutdown():
    permission = input("Do you want to shutdown your computer? (yes/no): ")

    if permission == "yes":
        choice = input("some app areyes still running \n Do you want to shutdown anyway or cancel? (shutdown/cancel): ")
        if choice == "shutdown":
            print("Shutting down...")
        else:    
            print("Aborting shutdown...")
            print("Shutdown cancelled.")
    else:
        print("Shutdown cancelled.")

shutdown()                