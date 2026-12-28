Hello team,
Today demonstrared the todays tasks by using the technologies python,fastapi,SQLiteand pytest

during the testing !4 has sucessfully passed and one didn't .
problem is - An order 3*10 saved a totalof 13 instead of 30

traced in the main.py by using the api input test_total_is_saved_correctly,logic total that is entered+ instead of * and also request Id
cause is- caluclated_total added quantity instead of multiplying, the Api input was wrong , the logic result was wrong and the db saved the wrong value.

fix- fixed by changing he + to * ,

Finallly 15 tests sucessfully passsed