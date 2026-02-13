import statistics

from unittest import case

menu = '''1. הדפס כמה פעמים המספר 20 מופיע ברשימה
2. הדפס את האינדקס של ההופעה הראשונה של 30
3. הוסף את המספר 99 לסוף הרשימה
4. הכנס את המספר 15 לאינדקס 2
5. מחק את ההופעה הראשונה של 20
6. הסר את הערך שנמצא באינדקס 3 באמצעות pop והדפס מה הוסר
7. הדפס את הערך המקסימלי ברשימה
8. הדפס את הערך המינימלי ברשימה
9. הדפס את סכום כל האיברים
10. הדפס את הממוצע בעזרת statistics.mean
11. הדפס כמה איברים יש ברשימה '''


numbers = [10, 20, 30, 20, 40, 50]

print(menu)

while True:

  task = int(input("בחר משימה:"))

  match task:
    case 1: # הדפס כמה פעמים המספר 20 מופיע ברשימה
      count_20 = numbers.count(20)
      print(count_20)

    case 2: # הדפס את האינדקס של ההופעה הראשונה של 30 (שימוש ב-index)
     index_30 = numbers.index(30)
     print(index_30)

    case 3:  # הוסף את המספר 99 לסוף הרשימה
        numbers.append(99)
        print(numbers)

    case 4: # הכנס את המפסר 15 לאינדקס 2 ברשימה
        numbers.insert(2, 15)
        print(numbers)
    case 5: # מחק את ההופעה הראשונה של הספרה 20 ברשימה
        numbers.remove(20)
        print(numbers)
    case 6: # הסר את הערך שנמצא באינדקס 3 והדפס מה הוסר
        removed_item = numbers.pop(3)
        print(removed_item)
        print(numbers)
    case 7: #הדפס את הערך המקסימלי ברשימה
        maximum = max(numbers)
        print(maximum)
    case 8:  # הדפס את הערך המינימלי ברשימה
        minimum = min(numbers)
        print(minimum)
    case 9: #הדפס את סכום כל האיברים ברשימה
        total_sum = sum(numbers)
        print(total_sum)
    case 10: # הדפס את ממוצע המספרים ברשימה
        average = statistics.mean(numbers)
        print(average)
    case 11: # ספור כמה איברים קיימים ברשימה
        count_items = len(numbers)
        print(count_items)
    case _:
        print("מספר לא תקין")
        break















