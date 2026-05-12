import pandas as pd
import numpy as np
import os
FILE_NAME = "applications.csv"
class CollegeTracker:

    def __init__(self):
        self.columns = ["ID", "Name", "College", "Fees", "LPA", "Status"]
        self.init_file()
    def init_file(self):
        if not os.path.exists(FILE_NAME):
            df = pd.DataFrame(columns=self.columns)
            df.to_csv(FILE_NAME, index=False)
    def load(self):
        return pd.read_csv(FILE_NAME)

    def save(self, df):
        df.to_csv(FILE_NAME, index=False)
    def validate_status(self, status):
        valid = {"Applied", "Accepted", "Rejected"}   
        return status in valid
    def add_app(self):
        df = self.load()

        try:
            app_id = len(df) + 1
            name = input("Name: ")
            college = input("College: ")
            fees = float(input("Fees: "))
            lpa = float(input("Expected LPA: "))
            status = input("Status (Applied/Accepted/Rejected): ")

            if not self.validate_status(status):
                print("Invalid status")
                return

            new_entry = {
                "ID": app_id,
                "Name": name,
                "College": college,
                "Fees": fees,
                "LPA": lpa,
                "Status": status
            }   

            df = pd.concat([df, pd.DataFrame([new_entry])], ignore_index=True)
            self.save(df)

            print("Application added.")

        except Exception as e:
            print("Error:", e)
    def view_apps(self):
        df = self.load()
        print(df)
    def search_app(self):
        df = self.load()
        name = input("Enter name to search: ")

        result = df[df["Name"] == name]

        if result.empty:
            print("No record found")
        else:
            print(result)
    def update_status(self):
        df = self.load()
        app_id = int(input("Enter ID: "))

        if app_id not in df["ID"].values:
            print("Invalid ID")
            return

        new_status = input("New Status: ")

        if not self.validate_status(new_status):
            print("Invalid status")
            return

        df.loc[df["ID"] == app_id, "Status"] = new_status
        self.save(df)

        print("Status updated.")
    def delete_app(self):
        df = self.load()
        app_id = int(input("Enter ID to delete: "))

        df = df[df["ID"] != app_id]
        self.save(df)

        print("Deleted successfully.")
    def analyze_data(self):
        df = self.load()

        if df.empty:
            print("No data available")
            return

        fees_array = np.array(df["Fees"])
        lpa_array = np.array(df["LPA"])

        print("----- ANALYSIS -----")
        print("Average Fees:", np.mean(fees_array))
        print("Max LPA:", np.max(lpa_array))
        print("Min Fees:", np.min(fees_array))
    def show_unique(self):
        df = self.load()
        unique_colleges = set(df["College"])  

        print("Unique Colleges:", unique_colleges)
    def suggest_best(self):
        df = self.load()

        if df.empty:
            print("No data available")
            return
        score = np.array(df["LPA"]) / np.array(df["Fees"])

        best_index = np.argmax(score)

        print("Best Option Based on LPA/Fees:")
        print(df.iloc[best_index])
    def menu(self):
        while True:
            print("\n--- MENU ---")
            print("1. Add Application")
            print("2. View Applications")
            print("3. Search")
            print("4. Update Status")
            print("5. Delete")
            print("6. Analyze Data")
            print("7. Show Unique Colleges")
            print("8. Suggest Best Option")
            print("9. Exit")

            choice = input("Enter choice: ")

            if choice == "1":
                self.add_app()
            elif choice == "2":
                self.view_apps()
            elif choice == "3":
                self.search_app()
            elif choice == "4":
                self.update_status()
            elif choice == "5":
                self.delete_app()
            elif choice == "6":
                self.analyze_data()
            elif choice == "7":
                self.show_unique()
            elif choice == "8":
                self.suggest_best()
            elif choice == "9":
                print("Exiting...")
                break
            else:
                print("Invalid choice")
if __name__ == "__main__":
    app = CollegeTracker()
    app.menu()