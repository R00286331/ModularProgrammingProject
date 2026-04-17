def main():
    filename = "golf_masters.txt"
    golfer_ids, player_names, par_score, cut_status = read_file("golf_masters.txt")
    choice = ""
while choice != "8":
    print("\nMenu")
    print("1. View Leaderboard")
    print("2. Delete a player")
    print("3. Add a new player")
    print("4. Update cut status")
    print("5. Placeholder for Exam")
    print("6. Placeholder for Exam")
    print("7. Placeholder for Exam")
    print("8. Quit and save")
choice = input("Enter choice: ")
