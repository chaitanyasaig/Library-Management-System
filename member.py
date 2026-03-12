class Member:

    def register_member(self):
        member_id = input("Enter Member ID: ")
        member_name = input("Enter Member Name: ")

        with open("members.txt","a") as member:
            member.write(f"{member_id},{member_name}\n")

        print("Member registered successfully")    

    def view_members(self):
        with open("members.txt","r") as members_list:

            for line in members_list:
                print(line)
