BLACK = {"red": 0.0, "green": 0.0, "blue": 0.0}
WHITE = {"red": 1.0, "green": 1.0, "blue": 1.0}
GREEN = {"red": 0.0, "green": 0.6, "blue": 0.2}
LIGHT_GREY = {"red": 0.9, "green": 0.9, "blue": 0.9}

STUDENT_ROWS = 1000
STUDENT_COLS = 3
COURSE_ROWS = 100
COURSE_COLS = 3
TEACHER_ROWS = 100
TEACHER_COLS = 3

header_format = {
    "backgroundColor": GREEN,
    "horizontalAlignment": "CENTER",
    "textFormat": {
        "foregroundColor": WHITE,
        "fontSize": 12,
        "bold": True,
    },
}

body_format = {
    "backgroundColor": LIGHT_GREY,
    "horizontalAlignment": "CENTER",
    "textFormat": {
        "foregroundColor": BLACK,
        "fontSize": 10,
        "bold": False,
    },
}
