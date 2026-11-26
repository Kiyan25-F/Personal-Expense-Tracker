import json
import os
import datetime
import time

data_file = "costs_data.json"

def save_data(data):
    with open(data_file,"w") as wd:
        json.dump(data,wd)

def load_data():
    if os.path.exists(data_file):
        with open(data_file,"r") as rd:
            return json.load(rd)

    return []

def get_cost():
    while True:
        cost = input("how much did u spend? ").strip()
        if cost:
            try:
                return int(cost)
            except:
                print("please just use of natural numbers. ")
        else:
            print("please enter how much did you spend.you have to full this item. ")
        time.sleep(1)
def get_category():
    global cat_menu
    cat_menu = ["food", "home", "work", "personal", "family", "other"]
    while True:
        check_category = input(f"for which category is it?\n{cat_menu}\nplease just enter one of above categories. ").strip()
        if check_category:
            if check_category in cat_menu:
                return check_category
            else:
                print("please just choose one of above categories")
        else:
            print("you have to full this item. ")    
        time.sleep(1)

def get_description():
    while True:
        user_description = input("Why did you spend it? ")
        check_answer = user_description.strip()
        if check_answer:       
            try:
                int(user_description)
                print("please add some words(too). ")
            except:
                return user_description     
        else:
            print("you have to full this item. ")
        time.sleep(1)

expenses_list = load_data()

menu ="""
----------Welcome----------

1.Add Expense
2.View All
3.Summary Report
4.Delete Expense
5.Delete all of costs in list
6.Save and Exit

choose one of above numbers ==> """

while True:
    time.sleep(1.5)
    user_input = input(menu)

    # اضافه کردن یک خرج،هزینه،توضیحات به لیست
    if user_input == "1":
        while True:
            stay_leave = input("wanna add a cost (yes or no)?  ").lower().strip()
            if stay_leave == "yes":
                amount = get_cost()
                print("\n")
                category = get_category()
                print("\n")
                description = get_description()
                print("\n")
                new_expense = {
                    "amount" : amount,
                    "category" : category,
                    "description" : description,
                    "date" : datetime.date.today()
                }
                expenses_list.append(new_expense)
                save_data(expenses_list)
                break
            elif stay_leave == "no":
                print("ok...backing to the menu.")
                break
            else:
                print("please just answer with yes or no.")
            time.sleep(1)
        time.sleep(2)
    # نمایش لیست
    elif user_input == "2":
        if expenses_list:
            for item in cat_menu:
                category_list = []
                for expense in expenses_list:
                    if expense["category"] == item:
                        category_list.append(expense)
                print(f"\n----------{item} expenses----------")
                for content in category_list:
                    print(f"Amount = {content["amount"]} , Category = {content["category"]} , Description = {content["description"]} , Date = {content["date"]}")
            
        else:
            print("your list is empty.")
        time.sleep(2.5)
    # گرفتن گزارش(یعنی برنامه بتونه خرج ها رو حساب کنه،و مقدار خرج مربوط به هر دسته رو نمایش بده.)
    elif user_input == "3":
        if not expenses_list:
            print("list is empty")
        else:
            most_cost_category = ""
            most_cost = 0
            during_cost = 0
            for cost_counter in cat_menu:
                during_cost = 0
                for cost_category in expenses_list:
                    if cost_category["category"] == cost_counter:
                        during_cost += cost_category["amount"]
                print(f"total expenses in {cost_counter} category ==> {during_cost}")
                if during_cost > most_cost:
                    most_cost = during_cost
                    most_cost_category = cost_counter
        print(f"most expenses is for {most_cost_category} category.\n expenses in this category ==> {most_cost}")
                    
        time.sleep(2.5)
    # حذف یک خرج از لیست
    elif user_input == "4":
        if not expenses_list:
            print("list is empty.")
        else:
            while True:
                delete_leave = input("want to delete a cost from your list (yes / no)?  ").strip().lower()
                if delete_leave == "yes":
                    user_choice_for_delete = input("from whitch category do you want to delete a cost? ").lower()
                    if not user_choice_for_delete in cat_menu:
                        print("We dont have this category in list.")
                    else:
                        target_categories = []
                        counter = 1
                        for title_of_cost in expenses_list:
                            if title_of_cost["category"] == user_choice_for_delete:
                                target_categories.append(title_of_cost)
                        print(f"-----These are the items you can delete.-----")
                        for list_for_delete in target_categories:
                            print(f"{counter}. Amount = {list_for_delete["amount"]} , Category = {list_for_delete["category"]} , Description = {list_for_delete["description"]} , Date = {list_for_delete["date"]}")
                            counter += 1
                        time.sleep(2)
                        while True:    
                            user_input_for_delete = input("Enter the number that you want to delete from your list =  ").strip()
                            if user_input_for_delete:
                                try:
                                    int_of_user_input = int(user_input_for_delete)
                                except ValueError:
                                    print("please just enter Natural numbers like 1,2,3,... \n")
                                time.sleep(1)
                                if int_of_user_input > len(target_categories):
                                    print("your number is more than the last number that you have in your list.\n")
                                else:
                                    expenses_list.remove(target_categories[int_of_user_input - 1])
                                    save_data(expenses_list)
                                    break
                            else:
                                print("please fill this form. \n")
                            time.sleep(2)

                elif delete_leave == "no":
                    print("ok.backing to menu...")
                    time.sleep(2.5)
                    break
                else:
                    print("please just answer with yes / no")
                    time.sleep(2.5)
        
    # حذف کل خرج ها
    elif user_input == "5":
        while True:
            sure_or_not = input("Are you sure you want to delete all your costs untill now?? (yes / no): ").lower().strip()
            if sure_or_not == "yes":
                expenses_list = []
                print("Your list is empty now..")
                save_data(expenses_list)
                time.sleep(1)
                break
            elif sure_or_not == "no":
                print("you saved your list.backing to menu...")
                time.sleep(1)
                break
            else:
                print("please just answer with yes or no")
                time.sleep(1)
    # ذخیره برنامه و خروج از برنامه.
    elif user_input == "6":
        leave_or_stay_in_app = input("Are you sure you want to leave ?? (yes / no): ").strip().lower()
        if leave_or_stay_in_app == "yes":
            save_data(expenses_list)
            print("Your list saved.Bye...")
            time.sleep(1.5)
            break
        elif leave_or_stay_in_app == "no":
            continue
        else:
            print("please just answer with yes or no")
    # گرفتن خطای ورودی نا مشخص
    else:
        print("please just choose between above numbers. ")