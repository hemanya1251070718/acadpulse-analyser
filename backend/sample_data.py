import json
import os

STUDENTS_DATA = [
    {
        "prn": "1251070718",
        "roll_no": "101",
        "name": "Hemanya Gillurkar",
        "division": "CS_A",
        "batch": "A1",
        "email": "hemanya.1251070718@acadpulse.edu",
        "attendance": 98.5,
        "marks": {
            "DS": {
                "mse": 30.0,
                "ese": 49.5,
                "lab": 20.0,
                "proj": 20.0
            },
            "LDM": {
                "mse": 29.5,
                "ese": 49.0,
                "lab": 20.0,
                "proj": 20.0
            },
            "OOP": {
                "mse": 30.0,
                "ese": 49.8,
                "lab": 20.0,
                "proj": 20.0
            },
            "DBMS": {
                "mse": 29.8,
                "ese": 49.2,
                "lab": 19.9,
                "proj": 19.9
            },
            "DM": {
                "mse": 30.0,
                "ese": 49.5,
                "lab": 20.0,
                "proj": 20.0
            },
            "CTC": {
                "mse": 30.0,
                "ese": 50.0,
                "lab": 20.0,
                "proj": 20.0
            },
            "RAD": {
                "mse": 30.0,
                "ese": 50.0,
                "lab": 20.0,
                "proj": 20.0
            }
        }
    },
    {
        "prn": "1251070369",
        "roll_no": "201",
        "name": "Hitaishi Bodele",
        "division": "CS_B",
        "batch": "B1",
        "email": "hitaishi.1251070369@acadpulse.edu",
        "attendance": 97.0,
        "marks": {
            "DS": {
                "mse": 29.0,
                "ese": 48.0,
                "lab": 19.5,
                "proj": 19.5
            },
            "LDM": {
                "mse": 28.5,
                "ese": 47.5,
                "lab": 19.0,
                "proj": 19.5
            },
            "OOP": {
                "mse": 29.6,
                "ese": 49.2,
                "lab": 19.8,
                "proj": 19.8
            },
            "DBMS": {
                "mse": 27.5,
                "ese": 46.1,
                "lab": 18.5,
                "proj": 18.5
            },
            "DM": {
                "mse": 29.0,
                "ese": 48.5,
                "lab": 19.5,
                "proj": 19.0
            },
            "CTC": {
                "mse": 28.8,
                "ese": 48.3,
                "lab": 19.4,
                "proj": 19.4
            },
            "RAD": {
                "mse": 29.7,
                "ese": 49.4,
                "lab": 19.9,
                "proj": 19.9
            }
        }
    },
    {
        "prn": "1251070246",
        "roll_no": "301",
        "name": "Himanshu Satupte",
        "division": "CS_C",
        "batch": "C1",
        "email": "himanshu.1251070246@acadpulse.edu",
        "attendance": 95.5,
        "marks": {
            "DS": {
                "mse": 28.5,
                "ese": 47.0,
                "lab": 19.0,
                "proj": 19.5
            },
            "LDM": {
                "mse": 28.0,
                "ese": 46.5,
                "lab": 19.0,
                "proj": 19.0
            },
            "OOP": {
                "mse": 29.1,
                "ese": 48.0,
                "lab": 19.5,
                "proj": 19.8
            },
            "DBMS": {
                "mse": 26.5,
                "ese": 44.3,
                "lab": 17.9,
                "proj": 18.2
            },
            "DM": {
                "mse": 28.5,
                "ese": 47.0,
                "lab": 19.0,
                "proj": 19.5
            },
            "CTC": {
                "mse": 28.5,
                "ese": 47.4,
                "lab": 19.2,
                "proj": 19.6
            },
            "RAD": {
                "mse": 28.2,
                "ese": 46.8,
                "lab": 19.0,
                "proj": 19.3
            }
        }
    },
    {
        "prn": "1251070893",
        "roll_no": "401",
        "name": "Harsh Agarwal",
        "division": "CS_D",
        "batch": "D1",
        "email": "agarwal.1251070893@acadpulse.edu",
        "attendance": 94.0,
        "marks": {
            "DS": {
                "mse": 28.0,
                "ese": 46.0,
                "lab": 19.0,
                "proj": 19.0
            },
            "LDM": {
                "mse": 27.5,
                "ese": 45.5,
                "lab": 18.5,
                "proj": 18.5
            },
            "OOP": {
                "mse": 27.9,
                "ese": 45.9,
                "lab": 18.9,
                "proj": 18.9
            },
            "DBMS": {
                "mse": 28.6,
                "ese": 46.8,
                "lab": 19.2,
                "proj": 19.2
            },
            "DM": {
                "mse": 28.0,
                "ese": 46.0,
                "lab": 19.0,
                "proj": 19.0
            },
            "CTC": {
                "mse": 30.0,
                "ese": 49.2,
                "lab": 20.0,
                "proj": 20.0
            },
            "RAD": {
                "mse": 29.2,
                "ese": 47.9,
                "lab": 19.7,
                "proj": 19.7
            }
        }
    },
    {
        "prn": "1251070898",
        "roll_no": "501",
        "name": "Kachave Aditya",
        "division": "CS_E",
        "batch": "E1",
        "email": "aditya.1251070898@acadpulse.edu",
        "attendance": 96.0,
        "marks": {
            "DS": {
                "mse": 28.0,
                "ese": 46.7,
                "lab": 20.0,
                "proj": 19.8
            },
            "LDM": {
                "mse": 27.4,
                "ese": 45.3,
                "lab": 20.0,
                "proj": 19.8
            },
            "OOP": {
                "mse": 29.7,
                "ese": 48.6,
                "lab": 20.0,
                "proj": 20.0
            },
            "DBMS": {
                "mse": 28.9,
                "ese": 47.4,
                "lab": 20.0,
                "proj": 20.0
            },
            "DM": {
                "mse": 28.3,
                "ese": 46.2,
                "lab": 20.0,
                "proj": 19.8
            },
            "CTC": {
                "mse": 27.8,
                "ese": 46.3,
                "lab": 20.0,
                "proj": 19.9
            },
            "RAD": {
                "mse": 30.0,
                "ese": 49.5,
                "lab": 20.0,
                "proj": 20.0
            }
        }
    },
    {
        "prn": "1251070870",
        "roll_no": "102",
        "name": "Jiya Bhandari",
        "division": "CS_A",
        "batch": "A2",
        "email": "jiya.1251070870@acadpulse.edu",
        "attendance": 93.1,
        "marks": {
            "DS": {
                "mse": 29.0,
                "ese": 46.5,
                "lab": 19.7,
                "proj": 20.0
            },
            "LDM": {
                "mse": 28.4,
                "ese": 45.1,
                "lab": 19.7,
                "proj": 20.0
            },
            "OOP": {
                "mse": 29.9,
                "ese": 47.4,
                "lab": 20.0,
                "proj": 20.0
            },
            "DBMS": {
                "mse": 27.9,
                "ese": 44.4,
                "lab": 19.1,
                "proj": 19.4
            },
            "DM": {
                "mse": 29.3,
                "ese": 46.0,
                "lab": 19.7,
                "proj": 20.0
            },
            "CTC": {
                "mse": 30.0,
                "ese": 49.2,
                "lab": 20.0,
                "proj": 20.0
            },
            "RAD": {
                "mse": 30.0,
                "ese": 49.0,
                "lab": 20.0,
                "proj": 20.0
            }
        }
    },
    {
        "prn": "1251071008",
        "roll_no": "202",
        "name": "Shivani Hiremath",
        "division": "CS_B",
        "batch": "B2",
        "email": "shivani.1251071008@acadpulse.edu",
        "attendance": 94.9,
        "marks": {
            "DS": {
                "mse": 28.8,
                "ese": 46.3,
                "lab": 19.2,
                "proj": 19.2
            },
            "LDM": {
                "mse": 28.2,
                "ese": 44.9,
                "lab": 19.2,
                "proj": 19.2
            },
            "OOP": {
                "mse": 29.7,
                "ese": 47.2,
                "lab": 19.8,
                "proj": 19.8
            },
            "DBMS": {
                "mse": 28.2,
                "ese": 44.9,
                "lab": 18.9,
                "proj": 18.9
            },
            "DM": {
                "mse": 29.1,
                "ese": 45.8,
                "lab": 19.2,
                "proj": 19.2
            },
            "CTC": {
                "mse": 28.6,
                "ese": 45.9,
                "lab": 19.3,
                "proj": 19.3
            },
            "RAD": {
                "mse": 30.0,
                "ese": 48.8,
                "lab": 20.0,
                "proj": 20.0
            }
        }
    },
    {
        "prn": "1251070230",
        "roll_no": "302",
        "name": "Mayur Hiralal Kaithwas",
        "division": "CS_C",
        "batch": "C2",
        "email": "mayur.1251070230@acadpulse.edu",
        "attendance": 96.0,
        "marks": {
            "DS": {
                "mse": 28.1,
                "ese": 46.1,
                "lab": 20.0,
                "proj": 19.6
            },
            "LDM": {
                "mse": 27.5,
                "ese": 44.7,
                "lab": 20.0,
                "proj": 19.6
            },
            "OOP": {
                "mse": 29.0,
                "ese": 47.0,
                "lab": 20.0,
                "proj": 20.0
            },
            "DBMS": {
                "mse": 28.5,
                "ese": 46.1,
                "lab": 20.0,
                "proj": 19.9
            },
            "DM": {
                "mse": 28.4,
                "ese": 45.6,
                "lab": 20.0,
                "proj": 19.6
            },
            "CTC": {
                "mse": 28.9,
                "ese": 47.0,
                "lab": 20.0,
                "proj": 20.0
            },
            "RAD": {
                "mse": 28.3,
                "ese": 46.1,
                "lab": 20.0,
                "proj": 19.9
            }
        }
    },
    {
        "prn": "1251070125",
        "roll_no": "402",
        "name": "Achala Vaibhav Hon",
        "division": "CS_D",
        "batch": "D2",
        "email": "achala.1251070125@acadpulse.edu",
        "attendance": 93.6,
        "marks": {
            "DS": {
                "mse": 27.5,
                "ese": 45.9,
                "lab": 19.6,
                "proj": 20.0
            },
            "LDM": {
                "mse": 26.9,
                "ese": 44.5,
                "lab": 19.6,
                "proj": 20.0
            },
            "OOP": {
                "mse": 26.2,
                "ese": 43.6,
                "lab": 18.9,
                "proj": 19.3
            },
            "DBMS": {
                "mse": 25.6,
                "ese": 42.7,
                "lab": 18.5,
                "proj": 18.9
            },
            "DM": {
                "mse": 27.8,
                "ese": 45.4,
                "lab": 19.6,
                "proj": 20.0
            },
            "CTC": {
                "mse": 29.5,
                "ese": 48.6,
                "lab": 20.0,
                "proj": 20.0
            },
            "RAD": {
                "mse": 26.7,
                "ese": 44.5,
                "lab": 19.3,
                "proj": 19.7
            }
        }
    },
    {
        "prn": "1251070193",
        "roll_no": "502",
        "name": "Rani Popat Jagtap",
        "division": "CS_E",
        "batch": "E2",
        "email": "rani.1251070193@acadpulse.edu",
        "attendance": 95.4,
        "marks": {
            "DS": {
                "mse": 28.9,
                "ese": 45.7,
                "lab": 19.0,
                "proj": 19.0
            },
            "LDM": {
                "mse": 28.3,
                "ese": 44.3,
                "lab": 19.0,
                "proj": 19.0
            },
            "OOP": {
                "mse": 30.0,
                "ese": 47.3,
                "lab": 19.9,
                "proj": 19.9
            },
            "DBMS": {
                "mse": 27.5,
                "ese": 43.2,
                "lab": 18.2,
                "proj": 18.2
            },
            "DM": {
                "mse": 29.2,
                "ese": 45.2,
                "lab": 19.0,
                "proj": 19.0
            },
            "CTC": {
                "mse": 29.2,
                "ese": 45.9,
                "lab": 19.3,
                "proj": 19.3
            },
            "RAD": {
                "mse": 29.2,
                "ese": 45.7,
                "lab": 19.3,
                "proj": 19.3
            }
        }
    },
    {
        "prn": "1251070314",
        "roll_no": "103",
        "name": "Kanchan Navnath Jogdand",
        "division": "CS_A",
        "batch": "A3",
        "email": "kanchan.1251070314@acadpulse.edu",
        "attendance": 92.2,
        "marks": {
            "DS": {
                "mse": 28.3,
                "ese": 45.5,
                "lab": 20.0,
                "proj": 19.5
            },
            "LDM": {
                "mse": 27.7,
                "ese": 44.1,
                "lab": 20.0,
                "proj": 19.5
            },
            "OOP": {
                "mse": 27.5,
                "ese": 43.9,
                "lab": 19.6,
                "proj": 19.1
            },
            "DBMS": {
                "mse": 29.2,
                "ese": 46.2,
                "lab": 20.0,
                "proj": 20.0
            },
            "DM": {
                "mse": 28.6,
                "ese": 45.0,
                "lab": 20.0,
                "proj": 19.5
            },
            "CTC": {
                "mse": 29.1,
                "ese": 46.4,
                "lab": 20.0,
                "proj": 20.0
            },
            "RAD": {
                "mse": 29.3,
                "ese": 46.6,
                "lab": 20.0,
                "proj": 20.0
            }
        }
    },
    {
        "prn": "1251070191",
        "roll_no": "203",
        "name": "Hrushikesh Sanjay Patil",
        "division": "CS_B",
        "batch": "B3",
        "email": "hrushikesh.1251070191@acadpulse.edu",
        "attendance": 94.0,
        "marks": {
            "DS": {
                "mse": 27.6,
                "ese": 45.3,
                "lab": 19.4,
                "proj": 19.9
            },
            "LDM": {
                "mse": 27.0,
                "ese": 43.9,
                "lab": 19.4,
                "proj": 19.9
            },
            "OOP": {
                "mse": 27.8,
                "ese": 45.1,
                "lab": 19.6,
                "proj": 20.0
            },
            "DBMS": {
                "mse": 28.5,
                "ese": 46.0,
                "lab": 20.0,
                "proj": 20.0
            },
            "DM": {
                "mse": 27.9,
                "ese": 44.8,
                "lab": 19.4,
                "proj": 19.9
            },
            "CTC": {
                "mse": 29.9,
                "ese": 48.3,
                "lab": 20.0,
                "proj": 20.0
            },
            "RAD": {
                "mse": 26.8,
                "ese": 43.9,
                "lab": 19.1,
                "proj": 19.6
            }
        }
    },
    {
        "prn": "1251071062",
        "roll_no": "303",
        "name": "Ujjwal Sanjay Jain",
        "division": "CS_C",
        "batch": "C3",
        "email": "ujjwal.1251071062@acadpulse.edu",
        "attendance": 95.9,
        "marks": {
            "DS": {
                "mse": 27.0,
                "ese": 45.1,
                "lab": 18.8,
                "proj": 18.8
            },
            "LDM": {
                "mse": 26.5,
                "ese": 43.7,
                "lab": 18.8,
                "proj": 18.8
            },
            "OOP": {
                "mse": 28.0,
                "ese": 46.0,
                "lab": 19.4,
                "proj": 19.4
            },
            "DBMS": {
                "mse": 26.2,
                "ese": 43.3,
                "lab": 18.3,
                "proj": 18.3
            },
            "DM": {
                "mse": 27.3,
                "ese": 44.6,
                "lab": 18.8,
                "proj": 18.8
            },
            "CTC": {
                "mse": 28.0,
                "ese": 46.3,
                "lab": 19.6,
                "proj": 19.6
            },
            "RAD": {
                "mse": 27.7,
                "ese": 45.8,
                "lab": 19.4,
                "proj": 19.4
            }
        }
    },
    {
        "prn": "1251070573",
        "roll_no": "403",
        "name": "Rohit Jadhav",
        "division": "CS_D",
        "batch": "D3",
        "email": "rohit.1251070573@acadpulse.edu",
        "attendance": 92.7,
        "marks": {
            "DS": {
                "mse": 28.4,
                "ese": 44.9,
                "lab": 19.8,
                "proj": 19.3
            },
            "LDM": {
                "mse": 27.8,
                "ese": 43.6,
                "lab": 19.8,
                "proj": 19.3
            },
            "OOP": {
                "mse": 28.3,
                "ese": 44.4,
                "lab": 19.8,
                "proj": 19.3
            },
            "DBMS": {
                "mse": 29.3,
                "ese": 45.6,
                "lab": 20.0,
                "proj": 19.9
            },
            "DM": {
                "mse": 28.7,
                "ese": 44.5,
                "lab": 19.8,
                "proj": 19.3
            },
            "CTC": {
                "mse": 28.2,
                "ese": 44.5,
                "lab": 19.9,
                "proj": 19.4
            },
            "RAD": {
                "mse": 30.0,
                "ese": 47.8,
                "lab": 20.0,
                "proj": 20.0
            }
        }
    },
    {
        "prn": "1251070348",
        "roll_no": "503",
        "name": "Jyotiraditya Mahendra Pawar",
        "division": "CS_E",
        "batch": "E3",
        "email": "jyotiraditya.1251070348@acadpulse.edu",
        "attendance": 94.5,
        "marks": {
            "DS": {
                "mse": 27.8,
                "ese": 44.7,
                "lab": 19.2,
                "proj": 19.7
            },
            "LDM": {
                "mse": 27.2,
                "ese": 43.4,
                "lab": 19.2,
                "proj": 19.7
            },
            "OOP": {
                "mse": 29.5,
                "ese": 46.7,
                "lab": 20.0,
                "proj": 20.0
            },
            "DBMS": {
                "mse": 25.9,
                "ese": 41.6,
                "lab": 18.1,
                "proj": 18.6
            },
            "DM": {
                "mse": 28.1,
                "ese": 44.3,
                "lab": 19.2,
                "proj": 19.7
            },
            "CTC": {
                "mse": 28.1,
                "ese": 44.9,
                "lab": 19.6,
                "proj": 20.0
            },
            "RAD": {
                "mse": 30.0,
                "ese": 47.6,
                "lab": 20.0,
                "proj": 20.0
            }
        }
    },
    {
        "prn": "1251071059",
        "roll_no": "104",
        "name": "Soham Jadhav",
        "division": "CS_A",
        "batch": "A1",
        "email": "soham.1251071059@acadpulse.edu",
        "attendance": 91.3,
        "marks": {
            "DS": {
                "mse": 27.1,
                "ese": 44.5,
                "lab": 18.7,
                "proj": 18.7
            },
            "LDM": {
                "mse": 26.6,
                "ese": 43.2,
                "lab": 18.7,
                "proj": 18.7
            },
            "OOP": {
                "mse": 27.3,
                "ese": 44.4,
                "lab": 18.9,
                "proj": 18.9
            },
            "DBMS": {
                "mse": 28.3,
                "ese": 45.6,
                "lab": 19.4,
                "proj": 19.4
            },
            "DM": {
                "mse": 27.4,
                "ese": 44.1,
                "lab": 18.7,
                "proj": 18.7
            },
            "CTC": {
                "mse": 28.1,
                "ese": 45.8,
                "lab": 19.5,
                "proj": 19.5
            },
            "RAD": {
                "mse": 28.6,
                "ese": 46.3,
                "lab": 19.7,
                "proj": 19.7
            }
        }
    },
    {
        "prn": "1251070203",
        "roll_no": "204",
        "name": "Kadam Pragati Balaji",
        "division": "CS_B",
        "batch": "B1",
        "email": "pragati.1251070203@acadpulse.edu",
        "attendance": 93.2,
        "marks": {
            "DS": {
                "mse": 26.5,
                "ese": 44.3,
                "lab": 19.6,
                "proj": 19.1
            },
            "LDM": {
                "mse": 26.0,
                "ese": 43.0,
                "lab": 19.6,
                "proj": 19.1
            },
            "OOP": {
                "mse": 25.4,
                "ese": 42.4,
                "lab": 19.0,
                "proj": 18.5
            },
            "DBMS": {
                "mse": 24.9,
                "ese": 41.5,
                "lab": 18.7,
                "proj": 18.2
            },
            "DM": {
                "mse": 26.8,
                "ese": 43.9,
                "lab": 19.6,
                "proj": 19.1
            },
            "CTC": {
                "mse": 27.8,
                "ese": 45.9,
                "lab": 20.0,
                "proj": 20.0
            },
            "RAD": {
                "mse": 28.7,
                "ese": 47.1,
                "lab": 20.0,
                "proj": 20.0
            }
        }
    },
    {
        "prn": "1251070575",
        "roll_no": "304",
        "name": "Kale Aditya Nitin",
        "division": "CS_C",
        "batch": "C1",
        "email": "aditya.1251070575@acadpulse.edu",
        "attendance": 95.0,
        "marks": {
            "DS": {
                "mse": 27.9,
                "ese": 44.1,
                "lab": 19.1,
                "proj": 19.6
            },
            "LDM": {
                "mse": 27.3,
                "ese": 42.8,
                "lab": 19.1,
                "proj": 19.6
            },
            "OOP": {
                "mse": 28.1,
                "ese": 44.0,
                "lab": 19.3,
                "proj": 19.8
            },
            "DBMS": {
                "mse": 27.8,
                "ese": 43.4,
                "lab": 19.1,
                "proj": 19.6
            },
            "DM": {
                "mse": 28.2,
                "ese": 43.7,
                "lab": 19.1,
                "proj": 19.6
            },
            "CTC": {
                "mse": 29.2,
                "ese": 45.7,
                "lab": 20.0,
                "proj": 20.0
            },
            "RAD": {
                "mse": 27.4,
                "ese": 43.1,
                "lab": 18.9,
                "proj": 19.4
            }
        }
    },
    {
        "prn": "1251070277",
        "roll_no": "404",
        "name": "Ishan Shailendra Sahu",
        "division": "CS_D",
        "batch": "D1",
        "email": "ishan.1251070277@acadpulse.edu",
        "attendance": 91.8,
        "marks": {
            "DS": {
                "mse": 27.3,
                "ese": 43.9,
                "lab": 18.5,
                "proj": 18.5
            },
            "LDM": {
                "mse": 26.8,
                "ese": 42.6,
                "lab": 18.5,
                "proj": 18.5
            },
            "OOP": {
                "mse": 28.3,
                "ese": 44.8,
                "lab": 19.1,
                "proj": 19.1
            },
            "DBMS": {
                "mse": 25.7,
                "ese": 41.1,
                "lab": 17.6,
                "proj": 17.6
            },
            "DM": {
                "mse": 27.6,
                "ese": 43.5,
                "lab": 18.5,
                "proj": 18.5
            },
            "CTC": {
                "mse": 27.6,
                "ese": 44.1,
                "lab": 18.8,
                "proj": 18.8
            },
            "RAD": {
                "mse": 28.1,
                "ese": 44.6,
                "lab": 19.1,
                "proj": 19.1
            }
        }
    },
    {
        "prn": "1251070165",
        "roll_no": "504",
        "name": "Shreehari Sudarshan Joshi",
        "division": "CS_E",
        "batch": "E1",
        "email": "shreehari.1251070165@acadpulse.edu",
        "attendance": 93.6,
        "marks": {
            "DS": {
                "mse": 26.7,
                "ese": 43.7,
                "lab": 19.5,
                "proj": 19.0
            },
            "LDM": {
                "mse": 26.2,
                "ese": 42.4,
                "lab": 19.5,
                "proj": 19.0
            },
            "OOP": {
                "mse": 26.1,
                "ese": 42.5,
                "lab": 19.2,
                "proj": 18.7
            },
            "DBMS": {
                "mse": 25.1,
                "ese": 41.0,
                "lab": 18.6,
                "proj": 18.1
            },
            "DM": {
                "mse": 27.0,
                "ese": 43.3,
                "lab": 19.5,
                "proj": 19.0
            },
            "CTC": {
                "mse": 27.5,
                "ese": 44.6,
                "lab": 20.0,
                "proj": 19.6
            },
            "RAD": {
                "mse": 26.9,
                "ese": 43.7,
                "lab": 19.8,
                "proj": 19.3
            }
        }
    },
    {
        "prn": "1251070784",
        "roll_no": "105",
        "name": "Jaimin Vipul Chudasama",
        "division": "CS_A",
        "batch": "A2",
        "email": "jaimin.1251070784@acadpulse.edu",
        "attendance": 90.4,
        "marks": {
            "DS": {
                "mse": 26.0,
                "ese": 43.5,
                "lab": 18.9,
                "proj": 19.4
            },
            "LDM": {
                "mse": 25.5,
                "ese": 42.2,
                "lab": 18.9,
                "proj": 19.4
            },
            "OOP": {
                "mse": 26.9,
                "ese": 44.4,
                "lab": 19.5,
                "proj": 20.0
            },
            "DBMS": {
                "mse": 24.2,
                "ese": 40.4,
                "lab": 17.8,
                "proj": 18.3
            },
            "DM": {
                "mse": 26.3,
                "ese": 43.1,
                "lab": 18.9,
                "proj": 19.4
            },
            "CTC": {
                "mse": 25.7,
                "ese": 43.0,
                "lab": 18.9,
                "proj": 19.5
            },
            "RAD": {
                "mse": 27.2,
                "ese": 44.9,
                "lab": 19.8,
                "proj": 20.0
            }
        }
    },
    {
        "prn": "1251070867",
        "roll_no": "205",
        "name": "Ayush Jha",
        "division": "CS_B",
        "batch": "B2",
        "email": "ayush.1251070867@acadpulse.edu",
        "attendance": 92.3,
        "marks": {
            "DS": {
                "mse": 27.4,
                "ese": 43.2,
                "lab": 18.4,
                "proj": 18.4
            },
            "LDM": {
                "mse": 26.9,
                "ese": 41.9,
                "lab": 18.4,
                "proj": 18.4
            },
            "OOP": {
                "mse": 27.4,
                "ese": 42.7,
                "lab": 18.4,
                "proj": 18.4
            },
            "DBMS": {
                "mse": 26.3,
                "ese": 41.2,
                "lab": 17.8,
                "proj": 17.8
            },
            "DM": {
                "mse": 27.7,
                "ese": 42.8,
                "lab": 18.4,
                "proj": 18.4
            },
            "CTC": {
                "mse": 29.7,
                "ese": 46.2,
                "lab": 19.9,
                "proj": 19.9
            },
            "RAD": {
                "mse": 29.4,
                "ese": 45.7,
                "lab": 19.7,
                "proj": 19.7
            }
        }
    },
    {
        "prn": "1251070416",
        "roll_no": "305",
        "name": "Kale Suraj Ganesh",
        "division": "CS_C",
        "batch": "C2",
        "email": "suraj.1251070416@acadpulse.edu",
        "attendance": 94.1,
        "marks": {
            "DS": {
                "mse": 26.8,
                "ese": 43.0,
                "lab": 19.3,
                "proj": 18.8
            },
            "LDM": {
                "mse": 26.3,
                "ese": 41.7,
                "lab": 19.3,
                "proj": 18.8
            },
            "OOP": {
                "mse": 25.8,
                "ese": 41.1,
                "lab": 18.7,
                "proj": 18.2
            },
            "DBMS": {
                "mse": 26.2,
                "ese": 41.7,
                "lab": 19.0,
                "proj": 18.5
            },
            "DM": {
                "mse": 27.1,
                "ese": 42.6,
                "lab": 19.3,
                "proj": 18.8
            },
            "CTC": {
                "mse": 27.8,
                "ese": 44.2,
                "lab": 20.0,
                "proj": 19.6
            },
            "RAD": {
                "mse": 28.3,
                "ese": 44.8,
                "lab": 20.0,
                "proj": 19.8
            }
        }
    },
    {
        "prn": "1251070826",
        "roll_no": "405",
        "name": "Soham Jadhav",
        "division": "CS_D",
        "batch": "D2",
        "email": "soham.1251070826@acadpulse.edu",
        "attendance": 90.9,
        "marks": {
            "DS": {
                "mse": 26.2,
                "ese": 42.8,
                "lab": 18.8,
                "proj": 19.3
            },
            "LDM": {
                "mse": 25.7,
                "ese": 41.5,
                "lab": 18.8,
                "proj": 19.3
            },
            "OOP": {
                "mse": 26.9,
                "ese": 43.4,
                "lab": 19.3,
                "proj": 19.8
            },
            "DBMS": {
                "mse": 25.1,
                "ese": 40.8,
                "lab": 18.2,
                "proj": 18.7
            },
            "DM": {
                "mse": 26.5,
                "ese": 42.4,
                "lab": 18.8,
                "proj": 19.3
            },
            "CTC": {
                "mse": 27.9,
                "ese": 45.0,
                "lab": 20.0,
                "proj": 20.0
            },
            "RAD": {
                "mse": 28.2,
                "ese": 45.3,
                "lab": 20.0,
                "proj": 20.0
            }
        }
    },
    {
        "prn": "1251070666",
        "roll_no": "505",
        "name": "Isha Anil Kulkarni",
        "division": "CS_E",
        "batch": "E2",
        "email": "isha.1251070666@acadpulse.edu",
        "attendance": 92.7,
        "marks": {
            "DS": {
                "mse": 25.5,
                "ese": 42.6,
                "lab": 18.2,
                "proj": 18.2
            },
            "LDM": {
                "mse": 25.0,
                "ese": 41.3,
                "lab": 18.2,
                "proj": 18.2
            },
            "OOP": {
                "mse": 24.2,
                "ese": 40.4,
                "lab": 17.5,
                "proj": 17.5
            },
            "DBMS": {
                "mse": 24.9,
                "ese": 41.3,
                "lab": 17.9,
                "proj": 17.9
            },
            "DM": {
                "mse": 25.8,
                "ese": 42.2,
                "lab": 18.2,
                "proj": 18.2
            },
            "CTC": {
                "mse": 25.5,
                "ese": 42.4,
                "lab": 18.4,
                "proj": 18.4
            },
            "RAD": {
                "mse": 26.9,
                "ese": 44.3,
                "lab": 19.2,
                "proj": 19.2
            }
        }
    },
    {
        "prn": "1251070323",
        "roll_no": "106",
        "name": "Iliyas Ismail Bhesti",
        "division": "CS_A",
        "batch": "A3",
        "email": "iliyas.1251070323@acadpulse.edu",
        "attendance": 89.6,
        "marks": {
            "DS": {
                "mse": 26.9,
                "ese": 42.4,
                "lab": 19.1,
                "proj": 18.6
            },
            "LDM": {
                "mse": 26.4,
                "ese": 41.1,
                "lab": 19.1,
                "proj": 18.6
            },
            "OOP": {
                "mse": 27.6,
                "ese": 43.0,
                "lab": 19.6,
                "proj": 19.1
            },
            "DBMS": {
                "mse": 25.8,
                "ese": 40.4,
                "lab": 18.5,
                "proj": 18.0
            },
            "DM": {
                "mse": 27.2,
                "ese": 42.0,
                "lab": 19.1,
                "proj": 18.6
            },
            "CTC": {
                "mse": 28.4,
                "ese": 44.3,
                "lab": 20.0,
                "proj": 19.7
            },
            "RAD": {
                "mse": 28.4,
                "ese": 44.1,
                "lab": 20.0,
                "proj": 19.6
            }
        }
    },
    {
        "prn": "1251071032",
        "roll_no": "206",
        "name": "Shivam Mahesh Jagtap",
        "division": "CS_B",
        "batch": "B3",
        "email": "shivam.1251071032@acadpulse.edu",
        "attendance": 91.4,
        "marks": {
            "DS": {
                "mse": 26.3,
                "ese": 42.2,
                "lab": 18.6,
                "proj": 19.1
            },
            "LDM": {
                "mse": 25.8,
                "ese": 40.9,
                "lab": 18.6,
                "proj": 19.1
            },
            "OOP": {
                "mse": 26.2,
                "ese": 41.7,
                "lab": 18.6,
                "proj": 19.1
            },
            "DBMS": {
                "mse": 25.0,
                "ese": 39.8,
                "lab": 17.8,
                "proj": 18.3
            },
            "DM": {
                "mse": 26.6,
                "ese": 41.8,
                "lab": 18.6,
                "proj": 19.1
            },
            "CTC": {
                "mse": 26.5,
                "ese": 42.3,
                "lab": 18.9,
                "proj": 19.5
            },
            "RAD": {
                "mse": 25.5,
                "ese": 40.8,
                "lab": 18.3,
                "proj": 18.8
            }
        }
    },
    {
        "prn": "1251070692",
        "roll_no": "306",
        "name": "Swara Hase",
        "division": "CS_C",
        "batch": "C3",
        "email": "swara.1251070692@acadpulse.edu",
        "attendance": 93.2,
        "marks": {
            "DS": {
                "mse": 25.7,
                "ese": 42.0,
                "lab": 18.0,
                "proj": 18.0
            },
            "LDM": {
                "mse": 25.2,
                "ese": 40.7,
                "lab": 18.0,
                "proj": 18.0
            },
            "OOP": {
                "mse": 26.4,
                "ese": 42.5,
                "lab": 18.5,
                "proj": 18.5
            },
            "DBMS": {
                "mse": 25.6,
                "ese": 41.4,
                "lab": 18.0,
                "proj": 18.0
            },
            "DM": {
                "mse": 26.0,
                "ese": 41.6,
                "lab": 18.0,
                "proj": 18.0
            },
            "CTC": {
                "mse": 26.4,
                "ese": 42.8,
                "lab": 18.6,
                "proj": 18.6
            },
            "RAD": {
                "mse": 26.4,
                "ese": 42.7,
                "lab": 18.5,
                "proj": 18.5
            }
        }
    },
    {
        "prn": "1251070815",
        "roll_no": "406",
        "name": "Shravani Ganesh Kakad",
        "division": "CS_D",
        "batch": "D3",
        "email": "shravani.1251070815@acadpulse.edu",
        "attendance": 90.0,
        "marks": {
            "DS": {
                "mse": 25.0,
                "ese": 41.8,
                "lab": 19.0,
                "proj": 18.5
            },
            "LDM": {
                "mse": 24.5,
                "ese": 40.5,
                "lab": 19.0,
                "proj": 18.5
            },
            "OOP": {
                "mse": 24.1,
                "ese": 40.2,
                "lab": 18.6,
                "proj": 18.1
            },
            "DBMS": {
                "mse": 23.4,
                "ese": 39.1,
                "lab": 18.1,
                "proj": 17.6
            },
            "DM": {
                "mse": 25.2,
                "ese": 41.4,
                "lab": 19.0,
                "proj": 18.5
            },
            "CTC": {
                "mse": 25.6,
                "ese": 42.6,
                "lab": 19.6,
                "proj": 19.1
            },
            "RAD": {
                "mse": 26.9,
                "ese": 44.2,
                "lab": 20.0,
                "proj": 19.8
            }
        }
    },
    {
        "prn": "1251070885",
        "roll_no": "506",
        "name": "Ishita Srivastava",
        "division": "CS_E",
        "batch": "E3",
        "email": "ishita.1251070885@acadpulse.edu",
        "attendance": 91.8,
        "marks": {
            "DS": {
                "mse": 26.4,
                "ese": 41.6,
                "lab": 18.4,
                "proj": 18.9
            },
            "LDM": {
                "mse": 25.9,
                "ese": 40.4,
                "lab": 18.4,
                "proj": 18.9
            },
            "OOP": {
                "mse": 27.1,
                "ese": 42.2,
                "lab": 18.9,
                "proj": 19.4
            },
            "DBMS": {
                "mse": 27.3,
                "ese": 42.4,
                "lab": 19.0,
                "proj": 19.5
            },
            "DM": {
                "mse": 26.7,
                "ese": 41.2,
                "lab": 18.4,
                "proj": 18.9
            },
            "CTC": {
                "mse": 28.4,
                "ese": 44.2,
                "lab": 19.8,
                "proj": 20.0
            },
            "RAD": {
                "mse": 27.6,
                "ese": 43.0,
                "lab": 19.3,
                "proj": 19.8
            }
        }
    },
    {
        "prn": "1251070855",
        "roll_no": "107",
        "name": "Harsh",
        "division": "CS_A",
        "batch": "A1",
        "email": "harsh.1251070855@acadpulse.edu",
        "attendance": 88.7,
        "marks": {
            "DS": {
                "mse": 25.8,
                "ese": 41.4,
                "lab": 17.9,
                "proj": 17.9
            },
            "LDM": {
                "mse": 25.3,
                "ese": 40.2,
                "lab": 17.9,
                "proj": 17.9
            },
            "OOP": {
                "mse": 27.5,
                "ese": 43.4,
                "lab": 19.0,
                "proj": 19.0
            },
            "DBMS": {
                "mse": 24.7,
                "ese": 39.4,
                "lab": 17.3,
                "proj": 17.3
            },
            "DM": {
                "mse": 26.1,
                "ese": 41.0,
                "lab": 17.9,
                "proj": 17.9
            },
            "CTC": {
                "mse": 28.3,
                "ese": 44.7,
                "lab": 19.5,
                "proj": 19.5
            },
            "RAD": {
                "mse": 26.5,
                "ese": 42.1,
                "lab": 18.4,
                "proj": 18.4
            }
        }
    },
    {
        "prn": "1251070424",
        "roll_no": "207",
        "name": "Sarthak Rajendra Jamdade",
        "division": "CS_B",
        "batch": "B1",
        "email": "sarthak.1251070424@acadpulse.edu",
        "attendance": 90.5,
        "marks": {
            "DS": {
                "mse": 25.2,
                "ese": 41.2,
                "lab": 18.8,
                "proj": 18.3
            },
            "LDM": {
                "mse": 24.7,
                "ese": 40.0,
                "lab": 18.8,
                "proj": 18.3
            },
            "OOP": {
                "mse": 25.4,
                "ese": 41.1,
                "lab": 19.0,
                "proj": 18.5
            },
            "DBMS": {
                "mse": 24.4,
                "ese": 39.6,
                "lab": 18.3,
                "proj": 17.8
            },
            "DM": {
                "mse": 25.5,
                "ese": 40.8,
                "lab": 18.8,
                "proj": 18.3
            },
            "CTC": {
                "mse": 25.6,
                "ese": 41.7,
                "lab": 19.3,
                "proj": 18.8
            },
            "RAD": {
                "mse": 25.1,
                "ese": 40.8,
                "lab": 18.9,
                "proj": 18.4
            }
        }
    },
    {
        "prn": "1251070226",
        "roll_no": "307",
        "name": "Kadam Samruddhi Balwant",
        "division": "CS_C",
        "batch": "C1",
        "email": "samruddhi.1251070226@acadpulse.edu",
        "attendance": 92.3,
        "marks": {
            "DS": {
                "mse": 24.5,
                "ese": 41.0,
                "lab": 18.3,
                "proj": 18.8
            },
            "LDM": {
                "mse": 24.0,
                "ese": 39.8,
                "lab": 18.3,
                "proj": 18.8
            },
            "OOP": {
                "mse": 24.1,
                "ese": 40.2,
                "lab": 18.2,
                "proj": 18.7
            },
            "DBMS": {
                "mse": 25.2,
                "ese": 41.5,
                "lab": 18.7,
                "proj": 19.2
            },
            "DM": {
                "mse": 24.7,
                "ese": 40.6,
                "lab": 18.3,
                "proj": 18.8
            },
            "CTC": {
                "mse": 27.1,
                "ese": 44.6,
                "lab": 20.0,
                "proj": 20.0
            },
            "RAD": {
                "mse": 26.4,
                "ese": 43.4,
                "lab": 19.6,
                "proj": 20.0
            }
        }
    },
    {
        "prn": "1251070992",
        "roll_no": "407",
        "name": "Shivjeet Jagdale",
        "division": "CS_D",
        "batch": "D1",
        "email": "shivjeet.1251070992@acadpulse.edu",
        "attendance": 89.1,
        "marks": {
            "DS": {
                "mse": 25.9,
                "ese": 40.8,
                "lab": 17.7,
                "proj": 17.7
            },
            "LDM": {
                "mse": 25.4,
                "ese": 39.6,
                "lab": 17.7,
                "proj": 17.7
            },
            "OOP": {
                "mse": 25.6,
                "ese": 40.0,
                "lab": 17.6,
                "proj": 17.6
            },
            "DBMS": {
                "mse": 26.8,
                "ese": 41.6,
                "lab": 18.3,
                "proj": 18.3
            },
            "DM": {
                "mse": 26.2,
                "ese": 40.4,
                "lab": 17.7,
                "proj": 17.7
            },
            "CTC": {
                "mse": 26.1,
                "ese": 40.9,
                "lab": 18.0,
                "proj": 18.0
            },
            "RAD": {
                "mse": 27.6,
                "ese": 42.9,
                "lab": 18.8,
                "proj": 18.8
            }
        }
    },
    {
        "prn": "1251070342",
        "roll_no": "507",
        "name": "Shravani Sakharam Kale",
        "division": "CS_E",
        "batch": "E1",
        "email": "shravani.1251070342@acadpulse.edu",
        "attendance": 91.0,
        "marks": {
            "DS": {
                "mse": 25.3,
                "ese": 40.6,
                "lab": 18.7,
                "proj": 18.2
            },
            "LDM": {
                "mse": 24.8,
                "ese": 39.4,
                "lab": 18.7,
                "proj": 18.2
            },
            "OOP": {
                "mse": 25.7,
                "ese": 40.8,
                "lab": 19.0,
                "proj": 18.5
            },
            "DBMS": {
                "mse": 25.2,
                "ese": 40.0,
                "lab": 18.7,
                "proj": 18.2
            },
            "DM": {
                "mse": 25.6,
                "ese": 40.2,
                "lab": 18.7,
                "proj": 18.2
            },
            "CTC": {
                "mse": 26.2,
                "ese": 41.7,
                "lab": 19.5,
                "proj": 19.0
            },
            "RAD": {
                "mse": 25.0,
                "ese": 39.9,
                "lab": 18.7,
                "proj": 18.1
            }
        }
    },
    {
        "prn": "1251070678",
        "roll_no": "108",
        "name": "Vedant Vinod Jaiswal",
        "division": "CS_A",
        "batch": "A2",
        "email": "vedant.1251070678@acadpulse.edu",
        "attendance": 87.8,
        "marks": {
            "DS": {
                "mse": 24.7,
                "ese": 40.4,
                "lab": 18.1,
                "proj": 18.6
            },
            "LDM": {
                "mse": 24.2,
                "ese": 39.2,
                "lab": 18.1,
                "proj": 18.6
            },
            "OOP": {
                "mse": 26.1,
                "ese": 42.0,
                "lab": 19.0,
                "proj": 19.5
            },
            "DBMS": {
                "mse": 24.9,
                "ese": 40.2,
                "lab": 18.2,
                "proj": 18.7
            },
            "DM": {
                "mse": 24.9,
                "ese": 40.0,
                "lab": 18.1,
                "proj": 18.6
            },
            "CTC": {
                "mse": 25.6,
                "ese": 41.5,
                "lab": 18.9,
                "proj": 19.4
            },
            "RAD": {
                "mse": 25.6,
                "ese": 41.4,
                "lab": 18.8,
                "proj": 19.3
            }
        }
    },
    {
        "prn": "1251070856",
        "roll_no": "208",
        "name": "Ishwari Umesh Honrao",
        "division": "CS_B",
        "batch": "B2",
        "email": "ishwari.1251070856@acadpulse.edu",
        "attendance": 89.6,
        "marks": {
            "DS": {
                "mse": 24.1,
                "ese": 40.2,
                "lab": 17.5,
                "proj": 17.5
            },
            "LDM": {
                "mse": 23.6,
                "ese": 39.0,
                "lab": 17.5,
                "proj": 17.5
            },
            "OOP": {
                "mse": 24.2,
                "ese": 40.1,
                "lab": 17.7,
                "proj": 17.7
            },
            "DBMS": {
                "mse": 22.8,
                "ese": 37.9,
                "lab": 16.7,
                "proj": 16.7
            },
            "DM": {
                "mse": 24.3,
                "ese": 39.8,
                "lab": 17.5,
                "proj": 17.5
            },
            "CTC": {
                "mse": 26.2,
                "ese": 43.0,
                "lab": 19.0,
                "proj": 19.0
            },
            "RAD": {
                "mse": 25.2,
                "ese": 41.6,
                "lab": 18.3,
                "proj": 18.3
            }
        }
    },
    {
        "prn": "1251071055",
        "roll_no": "308",
        "name": "Izyan Karim Lalani",
        "division": "CS_C",
        "batch": "C2",
        "email": "izyan.1251071055@acadpulse.edu",
        "attendance": 91.4,
        "marks": {
            "DS": {
                "mse": 25.4,
                "ese": 40.0,
                "lab": 18.5,
                "proj": 18.0
            },
            "LDM": {
                "mse": 24.9,
                "ese": 38.8,
                "lab": 18.5,
                "proj": 18.0
            },
            "OOP": {
                "mse": 24.3,
                "ese": 38.1,
                "lab": 17.9,
                "proj": 17.4
            },
            "DBMS": {
                "mse": 23.6,
                "ese": 37.0,
                "lab": 17.4,
                "proj": 16.9
            },
            "DM": {
                "mse": 25.7,
                "ese": 39.6,
                "lab": 18.5,
                "proj": 18.0
            },
            "CTC": {
                "mse": 27.1,
                "ese": 42.1,
                "lab": 19.7,
                "proj": 19.2
            },
            "RAD": {
                "mse": 26.1,
                "ese": 40.7,
                "lab": 19.1,
                "proj": 18.5
            }
        }
    },
    {
        "prn": "1251070431",
        "roll_no": "408",
        "name": "Jadhav Vivek Govind",
        "division": "CS_D",
        "batch": "D2",
        "email": "vivek.1251070431@acadpulse.edu",
        "attendance": 88.2,
        "marks": {
            "DS": {
                "mse": 24.8,
                "ese": 39.8,
                "lab": 17.9,
                "proj": 18.4
            },
            "LDM": {
                "mse": 24.3,
                "ese": 38.6,
                "lab": 17.9,
                "proj": 18.4
            },
            "OOP": {
                "mse": 24.2,
                "ese": 38.6,
                "lab": 17.6,
                "proj": 18.1
            },
            "DBMS": {
                "mse": 25.7,
                "ese": 40.6,
                "lab": 18.5,
                "proj": 19.0
            },
            "DM": {
                "mse": 25.0,
                "ese": 39.4,
                "lab": 17.9,
                "proj": 18.4
            },
            "CTC": {
                "mse": 24.4,
                "ese": 39.1,
                "lab": 17.9,
                "proj": 18.4
            },
            "RAD": {
                "mse": 24.2,
                "ese": 38.7,
                "lab": 17.7,
                "proj": 18.2
            }
        }
    },
    {
        "prn": "1251071039",
        "roll_no": "508",
        "name": "Shubham Kale",
        "division": "CS_E",
        "batch": "E2",
        "email": "shubham.1251071039@acadpulse.edu",
        "attendance": 90.1,
        "marks": {
            "DS": {
                "mse": 24.2,
                "ese": 39.6,
                "lab": 17.4,
                "proj": 17.4
            },
            "LDM": {
                "mse": 23.7,
                "ese": 38.4,
                "lab": 17.4,
                "proj": 17.4
            },
            "OOP": {
                "mse": 23.1,
                "ese": 37.7,
                "lab": 16.8,
                "proj": 16.8
            },
            "DBMS": {
                "mse": 22.6,
                "ese": 36.9,
                "lab": 16.5,
                "proj": 16.5
            },
            "DM": {
                "mse": 24.4,
                "ese": 39.2,
                "lab": 17.4,
                "proj": 17.4
            },
            "CTC": {
                "mse": 26.1,
                "ese": 42.1,
                "lab": 18.7,
                "proj": 18.7
            },
            "RAD": {
                "mse": 24.3,
                "ese": 39.5,
                "lab": 17.6,
                "proj": 17.6
            }
        }
    },
    {
        "prn": "1251070185",
        "roll_no": "109",
        "name": "Kadam Sharad Shankar",
        "division": "CS_A",
        "batch": "A3",
        "email": "sharad.1251070185@acadpulse.edu",
        "attendance": 86.9,
        "marks": {
            "DS": {
                "mse": 23.6,
                "ese": 39.4,
                "lab": 18.3,
                "proj": 17.8
            },
            "LDM": {
                "mse": 23.1,
                "ese": 38.2,
                "lab": 18.3,
                "proj": 17.8
            },
            "OOP": {
                "mse": 23.5,
                "ese": 38.9,
                "lab": 18.3,
                "proj": 17.8
            },
            "DBMS": {
                "mse": 23.0,
                "ese": 38.1,
                "lab": 18.0,
                "proj": 17.5
            },
            "DM": {
                "mse": 23.8,
                "ese": 39.0,
                "lab": 18.3,
                "proj": 17.8
            },
            "CTC": {
                "mse": 25.2,
                "ese": 41.5,
                "lab": 19.5,
                "proj": 19.0
            },
            "RAD": {
                "mse": 24.7,
                "ese": 40.7,
                "lab": 19.1,
                "proj": 18.6
            }
        }
    },
    {
        "prn": "1251070187",
        "roll_no": "209",
        "name": "Jyuthika Babaso Herwade",
        "division": "CS_B",
        "batch": "B3",
        "email": "jyuthika.1251070187@acadpulse.edu",
        "attendance": 88.7,
        "marks": {
            "DS": {
                "mse": 24.9,
                "ese": 39.2,
                "lab": 17.8,
                "proj": 18.3
            },
            "LDM": {
                "mse": 24.4,
                "ese": 38.0,
                "lab": 17.8,
                "proj": 18.3
            },
            "OOP": {
                "mse": 24.3,
                "ese": 38.0,
                "lab": 17.5,
                "proj": 18.0
            },
            "DBMS": {
                "mse": 23.3,
                "ese": 36.5,
                "lab": 16.9,
                "proj": 17.4
            },
            "DM": {
                "mse": 25.1,
                "ese": 38.8,
                "lab": 17.8,
                "proj": 18.3
            },
            "CTC": {
                "mse": 26.3,
                "ese": 41.0,
                "lab": 18.8,
                "proj": 19.4
            },
            "RAD": {
                "mse": 26.8,
                "ese": 41.6,
                "lab": 19.1,
                "proj": 19.6
            }
        }
    },
    {
        "prn": "1251071029",
        "roll_no": "309",
        "name": "Janhavi Pradip Kadukar",
        "division": "CS_C",
        "batch": "C3",
        "email": "janhavi.1251071029@acadpulse.edu",
        "attendance": 90.5,
        "marks": {
            "DS": {
                "mse": 24.3,
                "ese": 39.0,
                "lab": 17.2,
                "proj": 17.2
            },
            "LDM": {
                "mse": 23.8,
                "ese": 37.8,
                "lab": 17.2,
                "proj": 17.2
            },
            "OOP": {
                "mse": 24.2,
                "ese": 38.5,
                "lab": 17.2,
                "proj": 17.2
            },
            "DBMS": {
                "mse": 23.7,
                "ese": 37.7,
                "lab": 16.9,
                "proj": 16.9
            },
            "DM": {
                "mse": 24.5,
                "ese": 38.6,
                "lab": 17.2,
                "proj": 17.2
            },
            "CTC": {
                "mse": 26.2,
                "ese": 41.4,
                "lab": 18.5,
                "proj": 18.5
            },
            "RAD": {
                "mse": 25.9,
                "ese": 41.0,
                "lab": 18.3,
                "proj": 18.3
            }
        }
    },
    {
        "prn": "1251070804",
        "roll_no": "409",
        "name": "Hasti Shashikant Patil",
        "division": "CS_D",
        "batch": "D3",
        "email": "hasti.1251070804@acadpulse.edu",
        "attendance": 87.4,
        "marks": {
            "DS": {
                "mse": 23.7,
                "ese": 38.8,
                "lab": 18.2,
                "proj": 17.7
            },
            "LDM": {
                "mse": 23.2,
                "ese": 37.6,
                "lab": 18.2,
                "proj": 17.7
            },
            "OOP": {
                "mse": 23.3,
                "ese": 37.9,
                "lab": 18.1,
                "proj": 17.6
            },
            "DBMS": {
                "mse": 23.4,
                "ese": 37.9,
                "lab": 18.0,
                "proj": 17.5
            },
            "DM": {
                "mse": 23.9,
                "ese": 38.4,
                "lab": 18.2,
                "proj": 17.7
            },
            "CTC": {
                "mse": 24.8,
                "ese": 40.2,
                "lab": 19.1,
                "proj": 18.6
            },
            "RAD": {
                "mse": 25.3,
                "ese": 40.8,
                "lab": 19.3,
                "proj": 18.8
            }
        }
    },
    {
        "prn": "1251071041",
        "roll_no": "509",
        "name": "Harshad Mahadik",
        "division": "CS_E",
        "batch": "E3",
        "email": "harshad.1251071041@acadpulse.edu",
        "attendance": 89.2,
        "marks": {
            "DS": {
                "mse": 23.1,
                "ese": 38.6,
                "lab": 17.6,
                "proj": 18.1
            },
            "LDM": {
                "mse": 22.6,
                "ese": 37.4,
                "lab": 17.6,
                "proj": 18.1
            },
            "OOP": {
                "mse": 21.7,
                "ese": 36.3,
                "lab": 16.9,
                "proj": 17.4
            },
            "DBMS": {
                "mse": 23.3,
                "ese": 38.4,
                "lab": 17.7,
                "proj": 18.2
            },
            "DM": {
                "mse": 23.3,
                "ese": 38.2,
                "lab": 17.6,
                "proj": 18.1
            },
            "CTC": {
                "mse": 23.7,
                "ese": 39.3,
                "lab": 18.2,
                "proj": 18.7
            },
            "RAD": {
                "mse": 22.4,
                "ese": 37.5,
                "lab": 17.4,
                "proj": 17.9
            }
        }
    },
    {
        "prn": "1251070757",
        "roll_no": "110",
        "name": "Aditi Sandip Kadilag",
        "division": "CS_A",
        "batch": "A1",
        "email": "aditi.1251070757@acadpulse.edu",
        "attendance": 86.0,
        "marks": {
            "DS": {
                "mse": 24.4,
                "ese": 38.4,
                "lab": 17.1,
                "proj": 17.1
            },
            "LDM": {
                "mse": 23.9,
                "ese": 37.2,
                "lab": 17.1,
                "proj": 17.1
            },
            "OOP": {
                "mse": 25.3,
                "ese": 39.3,
                "lab": 17.7,
                "proj": 17.7
            },
            "DBMS": {
                "mse": 24.3,
                "ese": 37.8,
                "lab": 17.1,
                "proj": 17.1
            },
            "DM": {
                "mse": 24.6,
                "ese": 38.0,
                "lab": 17.1,
                "proj": 17.1
            },
            "CTC": {
                "mse": 25.5,
                "ese": 39.8,
                "lab": 18.0,
                "proj": 18.0
            },
            "RAD": {
                "mse": 25.8,
                "ese": 40.1,
                "lab": 18.1,
                "proj": 18.1
            }
        }
    },
    {
        "prn": "1251070311",
        "roll_no": "210",
        "name": "Apeksha Ramesh Kale",
        "division": "CS_B",
        "batch": "B1",
        "email": "apeksha.1251070311@acadpulse.edu",
        "attendance": 87.8,
        "marks": {
            "DS": {
                "mse": 23.8,
                "ese": 38.2,
                "lab": 18.0,
                "proj": 17.5
            },
            "LDM": {
                "mse": 23.3,
                "ese": 37.1,
                "lab": 18.0,
                "proj": 17.5
            },
            "OOP": {
                "mse": 23.2,
                "ese": 37.0,
                "lab": 17.7,
                "proj": 17.2
            },
            "DBMS": {
                "mse": 25.0,
                "ese": 39.4,
                "lab": 18.7,
                "proj": 18.2
            },
            "DM": {
                "mse": 24.0,
                "ese": 37.8,
                "lab": 18.0,
                "proj": 17.5
            },
            "CTC": {
                "mse": 24.9,
                "ese": 39.6,
                "lab": 18.9,
                "proj": 18.4
            },
            "RAD": {
                "mse": 25.9,
                "ese": 40.9,
                "lab": 19.4,
                "proj": 18.9
            }
        }
    },
    {
        "prn": "1251070453",
        "roll_no": "310",
        "name": "Ishita Jitendra Deshmukh",
        "division": "CS_C",
        "batch": "C1",
        "email": "ishita.1251070453@acadpulse.edu",
        "attendance": 89.6,
        "marks": {
            "DS": {
                "mse": 23.2,
                "ese": 38.0,
                "lab": 17.4,
                "proj": 17.9
            },
            "LDM": {
                "mse": 22.7,
                "ese": 36.9,
                "lab": 17.4,
                "proj": 17.9
            },
            "OOP": {
                "mse": 23.3,
                "ese": 37.9,
                "lab": 17.6,
                "proj": 18.1
            },
            "DBMS": {
                "mse": 22.6,
                "ese": 36.8,
                "lab": 17.1,
                "proj": 17.6
            },
            "DM": {
                "mse": 23.4,
                "ese": 37.6,
                "lab": 17.4,
                "proj": 17.9
            },
            "CTC": {
                "mse": 23.8,
                "ese": 38.7,
                "lab": 18.0,
                "proj": 18.5
            },
            "RAD": {
                "mse": 24.8,
                "ese": 40.0,
                "lab": 18.5,
                "proj": 19.0
            }
        }
    },
    {
        "prn": "1251070240",
        "roll_no": "410",
        "name": "Rudra",
        "division": "CS_D",
        "batch": "D1",
        "email": "rudra.1251070240@acadpulse.edu",
        "attendance": 86.5,
        "marks": {
            "DS": {
                "mse": 22.6,
                "ese": 37.8,
                "lab": 16.9,
                "proj": 16.9
            },
            "LDM": {
                "mse": 22.1,
                "ese": 36.7,
                "lab": 16.9,
                "proj": 16.9
            },
            "OOP": {
                "mse": 22.5,
                "ese": 37.3,
                "lab": 16.9,
                "proj": 16.9
            },
            "DBMS": {
                "mse": 22.5,
                "ese": 37.3,
                "lab": 16.9,
                "proj": 16.9
            },
            "DM": {
                "mse": 22.8,
                "ese": 37.4,
                "lab": 16.9,
                "proj": 16.9
            },
            "CTC": {
                "mse": 22.6,
                "ese": 37.8,
                "lab": 17.1,
                "proj": 17.1
            },
            "RAD": {
                "mse": 22.2,
                "ese": 37.0,
                "lab": 16.8,
                "proj": 16.8
            }
        }
    },
    {
        "prn": "1251071053",
        "roll_no": "510",
        "name": "Harshal Tapade",
        "division": "CS_E",
        "batch": "E1",
        "email": "harshal.1251071053@acadpulse.edu",
        "attendance": 88.3,
        "marks": {
            "DS": {
                "mse": 24.0,
                "ese": 37.6,
                "lab": 17.8,
                "proj": 17.3
            },
            "LDM": {
                "mse": 23.5,
                "ese": 36.5,
                "lab": 17.8,
                "proj": 17.3
            },
            "OOP": {
                "mse": 24.1,
                "ese": 37.5,
                "lab": 18.0,
                "proj": 17.5
            },
            "DBMS": {
                "mse": 24.7,
                "ese": 38.1,
                "lab": 18.2,
                "proj": 17.7
            },
            "DM": {
                "mse": 24.2,
                "ese": 37.2,
                "lab": 17.8,
                "proj": 17.3
            },
            "CTC": {
                "mse": 25.8,
                "ese": 40.0,
                "lab": 19.1,
                "proj": 18.6
            },
            "RAD": {
                "mse": 25.6,
                "ese": 39.6,
                "lab": 18.9,
                "proj": 18.4
            }
        }
    },
    {
        "prn": "1252070648",
        "roll_no": "111",
        "name": "Jayesh Amit Vishwakarma",
        "division": "CS_A",
        "batch": "A2",
        "email": "jayesh.1252070648@acadpulse.edu",
        "attendance": 85.1,
        "marks": {
            "DS": {
                "mse": 23.3,
                "ese": 37.4,
                "lab": 17.3,
                "proj": 17.8
            },
            "LDM": {
                "mse": 22.8,
                "ese": 36.3,
                "lab": 17.3,
                "proj": 17.8
            },
            "OOP": {
                "mse": 22.4,
                "ese": 35.9,
                "lab": 16.9,
                "proj": 17.4
            },
            "DBMS": {
                "mse": 21.7,
                "ese": 34.8,
                "lab": 16.4,
                "proj": 16.9
            },
            "DM": {
                "mse": 23.5,
                "ese": 37.0,
                "lab": 17.3,
                "proj": 17.8
            },
            "CTC": {
                "mse": 25.6,
                "ese": 40.5,
                "lab": 18.9,
                "proj": 19.4
            },
            "RAD": {
                "mse": 23.9,
                "ese": 38.0,
                "lab": 17.8,
                "proj": 18.3
            }
        }
    },
    {
        "prn": "1251070541",
        "roll_no": "211",
        "name": "Ayush Umesh Jambagi",
        "division": "CS_B",
        "batch": "B2",
        "email": "ayush.1251070541@acadpulse.edu",
        "attendance": 86.9,
        "marks": {
            "DS": {
                "mse": 22.7,
                "ese": 37.2,
                "lab": 16.7,
                "proj": 16.7
            },
            "LDM": {
                "mse": 22.2,
                "ese": 36.1,
                "lab": 16.7,
                "proj": 16.7
            },
            "OOP": {
                "mse": 22.8,
                "ese": 37.1,
                "lab": 16.9,
                "proj": 16.9
            },
            "DBMS": {
                "mse": 22.4,
                "ese": 36.3,
                "lab": 16.5,
                "proj": 16.5
            },
            "DM": {
                "mse": 22.9,
                "ese": 36.8,
                "lab": 16.7,
                "proj": 16.7
            },
            "CTC": {
                "mse": 25.0,
                "ese": 40.3,
                "lab": 18.3,
                "proj": 18.3
            },
            "RAD": {
                "mse": 23.5,
                "ese": 38.2,
                "lab": 17.4,
                "proj": 17.4
            }
        }
    },
    {
        "prn": "1251070315",
        "roll_no": "311",
        "name": "Pruthviraj Kakarwal",
        "division": "CS_C",
        "batch": "C2",
        "email": "pruthviraj.1251070315@acadpulse.edu",
        "attendance": 88.8,
        "marks": {
            "DS": {
                "mse": 22.1,
                "ese": 37.0,
                "lab": 17.7,
                "proj": 17.2
            },
            "LDM": {
                "mse": 21.7,
                "ese": 35.9,
                "lab": 17.7,
                "proj": 17.2
            },
            "OOP": {
                "mse": 22.3,
                "ese": 36.9,
                "lab": 17.9,
                "proj": 17.4
            },
            "DBMS": {
                "mse": 23.1,
                "ese": 37.9,
                "lab": 18.3,
                "proj": 17.8
            },
            "DM": {
                "mse": 22.3,
                "ese": 36.6,
                "lab": 17.7,
                "proj": 17.2
            },
            "CTC": {
                "mse": 21.9,
                "ese": 36.6,
                "lab": 17.8,
                "proj": 17.3
            },
            "RAD": {
                "mse": 22.7,
                "ese": 37.6,
                "lab": 18.2,
                "proj": 17.7
            }
        }
    },
    {
        "prn": "1251070307",
        "roll_no": "411",
        "name": "Rishabh Kanhaiya Joshi",
        "division": "CS_D",
        "batch": "D2",
        "email": "rishabh.1251070307@acadpulse.edu",
        "attendance": 85.6,
        "marks": {
            "DS": {
                "mse": 23.5,
                "ese": 36.8,
                "lab": 17.1,
                "proj": 17.6
            },
            "LDM": {
                "mse": 23.0,
                "ese": 35.7,
                "lab": 17.1,
                "proj": 17.6
            },
            "OOP": {
                "mse": 24.9,
                "ese": 38.4,
                "lab": 18.0,
                "proj": 18.5
            },
            "DBMS": {
                "mse": 21.7,
                "ese": 33.8,
                "lab": 16.0,
                "proj": 16.5
            },
            "DM": {
                "mse": 23.7,
                "ese": 36.4,
                "lab": 17.1,
                "proj": 17.6
            },
            "CTC": {
                "mse": 25.8,
                "ese": 39.9,
                "lab": 18.7,
                "proj": 19.2
            },
            "RAD": {
                "mse": 23.4,
                "ese": 36.3,
                "lab": 17.2,
                "proj": 17.7
            }
        }
    },
    {
        "prn": "1251070887",
        "roll_no": "511",
        "name": "Jakate Arnav Gopal",
        "division": "CS_E",
        "batch": "E2",
        "email": "arnav.1251070887@acadpulse.edu",
        "attendance": 87.4,
        "marks": {
            "DS": {
                "mse": 22.8,
                "ese": 36.6,
                "lab": 16.6,
                "proj": 16.6
            },
            "LDM": {
                "mse": 22.3,
                "ese": 35.5,
                "lab": 16.6,
                "proj": 16.6
            },
            "OOP": {
                "mse": 21.7,
                "ese": 34.7,
                "lab": 16.0,
                "proj": 16.0
            },
            "DBMS": {
                "mse": 22.2,
                "ese": 35.4,
                "lab": 16.3,
                "proj": 16.3
            },
            "DM": {
                "mse": 23.0,
                "ese": 36.2,
                "lab": 16.6,
                "proj": 16.6
            },
            "CTC": {
                "mse": 22.3,
                "ese": 35.8,
                "lab": 16.5,
                "proj": 16.5
            },
            "RAD": {
                "mse": 22.4,
                "ese": 35.8,
                "lab": 16.5,
                "proj": 16.5
            }
        }
    },
    {
        "prn": "1251070122",
        "roll_no": "112",
        "name": "Harshada Hanumant Jadhav",
        "division": "CS_A",
        "batch": "A3",
        "email": "harshada.1251070122@acadpulse.edu",
        "attendance": 84.2,
        "marks": {
            "DS": {
                "mse": 22.2,
                "ese": 36.4,
                "lab": 17.5,
                "proj": 17.0
            },
            "LDM": {
                "mse": 21.8,
                "ese": 35.3,
                "lab": 17.5,
                "proj": 17.0
            },
            "OOP": {
                "mse": 23.9,
                "ese": 38.4,
                "lab": 18.6,
                "proj": 18.1
            },
            "DBMS": {
                "mse": 23.4,
                "ese": 37.6,
                "lab": 18.2,
                "proj": 17.7
            },
            "DM": {
                "mse": 22.4,
                "ese": 36.0,
                "lab": 17.5,
                "proj": 17.0
            },
            "CTC": {
                "mse": 22.0,
                "ese": 35.9,
                "lab": 17.6,
                "proj": 17.1
            },
            "RAD": {
                "mse": 21.8,
                "ese": 35.6,
                "lab": 17.4,
                "proj": 16.9
            }
        }
    },
    {
        "prn": "1251070407",
        "roll_no": "212",
        "name": "Jadhav Shrikant Vilas",
        "division": "CS_B",
        "batch": "B3",
        "email": "shrikant.1251070407@acadpulse.edu",
        "attendance": 86.0,
        "marks": {
            "DS": {
                "mse": 21.6,
                "ese": 36.2,
                "lab": 17.0,
                "proj": 17.5
            },
            "LDM": {
                "mse": 21.2,
                "ese": 35.1,
                "lab": 17.0,
                "proj": 17.5
            },
            "OOP": {
                "mse": 21.5,
                "ese": 35.7,
                "lab": 17.0,
                "proj": 17.5
            },
            "DBMS": {
                "mse": 22.8,
                "ese": 37.4,
                "lab": 17.7,
                "proj": 18.2
            },
            "DM": {
                "mse": 21.8,
                "ese": 35.8,
                "lab": 17.0,
                "proj": 17.5
            },
            "CTC": {
                "mse": 22.4,
                "ese": 37.1,
                "lab": 17.7,
                "proj": 18.2
            },
            "RAD": {
                "mse": 22.2,
                "ese": 36.8,
                "lab": 17.5,
                "proj": 18.0
            }
        }
    },
    {
        "prn": "1251070998",
        "roll_no": "312",
        "name": "Darsh Jaiswal",
        "division": "CS_C",
        "batch": "C3",
        "email": "darsh.1251070998@acadpulse.edu",
        "attendance": 87.9,
        "marks": {
            "DS": {
                "mse": 23.0,
                "ese": 36.0,
                "lab": 16.4,
                "proj": 16.4
            },
            "LDM": {
                "mse": 22.5,
                "ese": 34.9,
                "lab": 16.4,
                "proj": 16.4
            },
            "OOP": {
                "mse": 24.6,
                "ese": 38.0,
                "lab": 17.5,
                "proj": 17.5
            },
            "DBMS": {
                "mse": 22.9,
                "ese": 35.5,
                "lab": 16.4,
                "proj": 16.4
            },
            "DM": {
                "mse": 23.2,
                "ese": 35.6,
                "lab": 16.4,
                "proj": 16.4
            },
            "CTC": {
                "mse": 25.0,
                "ese": 38.7,
                "lab": 17.8,
                "proj": 17.8
            },
            "RAD": {
                "mse": 23.3,
                "ese": 36.2,
                "lab": 16.7,
                "proj": 16.7
            }
        }
    },
    {
        "prn": "1251070100",
        "roll_no": "412",
        "name": "Pranali Pramod Ingle",
        "division": "CS_D",
        "batch": "D3",
        "email": "pranali.1251070100@acadpulse.edu",
        "attendance": 84.7,
        "marks": {
            "DS": {
                "mse": 22.3,
                "ese": 35.8,
                "lab": 17.3,
                "proj": 16.8
            },
            "LDM": {
                "mse": 21.9,
                "ese": 34.7,
                "lab": 17.3,
                "proj": 16.8
            },
            "OOP": {
                "mse": 21.2,
                "ese": 33.9,
                "lab": 16.7,
                "proj": 16.2
            },
            "DBMS": {
                "mse": 23.0,
                "ese": 36.3,
                "lab": 17.7,
                "proj": 17.2
            },
            "DM": {
                "mse": 22.5,
                "ese": 35.4,
                "lab": 17.3,
                "proj": 16.8
            },
            "CTC": {
                "mse": 23.3,
                "ese": 37.1,
                "lab": 18.2,
                "proj": 17.6
            },
            "RAD": {
                "mse": 23.9,
                "ese": 37.8,
                "lab": 18.4,
                "proj": 17.9
            }
        }
    },
    {
        "prn": "1251070497",
        "roll_no": "512",
        "name": "Jadhav Atharv Santaji",
        "division": "CS_E",
        "batch": "E3",
        "email": "atharv.1251070497@acadpulse.edu",
        "attendance": 86.5,
        "marks": {
            "DS": {
                "mse": 21.7,
                "ese": 35.6,
                "lab": 16.8,
                "proj": 17.3
            },
            "LDM": {
                "mse": 21.3,
                "ese": 34.5,
                "lab": 16.8,
                "proj": 17.3
            },
            "OOP": {
                "mse": 21.3,
                "ese": 34.8,
                "lab": 16.7,
                "proj": 17.2
            },
            "DBMS": {
                "mse": 20.2,
                "ese": 33.0,
                "lab": 15.9,
                "proj": 16.4
            },
            "DM": {
                "mse": 21.9,
                "ese": 35.2,
                "lab": 16.8,
                "proj": 17.3
            },
            "CTC": {
                "mse": 23.0,
                "ese": 37.2,
                "lab": 17.8,
                "proj": 18.3
            },
            "RAD": {
                "mse": 21.5,
                "ese": 35.1,
                "lab": 16.9,
                "proj": 17.4
            }
        }
    },
    {
        "prn": "1251070112",
        "roll_no": "113",
        "name": "Zoya Sameer Inamdar",
        "division": "CS_A",
        "batch": "A1",
        "email": "zoya.1251070112@acadpulse.edu",
        "attendance": 83.3,
        "marks": {
            "DS": {
                "mse": 21.1,
                "ese": 35.4,
                "lab": 16.2,
                "proj": 16.2
            },
            "LDM": {
                "mse": 20.7,
                "ese": 34.3,
                "lab": 16.2,
                "proj": 16.2
            },
            "OOP": {
                "mse": 20.7,
                "ese": 34.5,
                "lab": 16.1,
                "proj": 16.1
            },
            "DBMS": {
                "mse": 19.3,
                "ese": 32.5,
                "lab": 15.1,
                "proj": 15.1
            },
            "DM": {
                "mse": 21.3,
                "ese": 35.0,
                "lab": 16.2,
                "proj": 16.2
            },
            "CTC": {
                "mse": 22.1,
                "ese": 36.6,
                "lab": 17.0,
                "proj": 17.0
            },
            "RAD": {
                "mse": 21.7,
                "ese": 35.9,
                "lab": 16.7,
                "proj": 16.7
            }
        }
    },
    {
        "prn": "1251070747",
        "roll_no": "213",
        "name": "Isha Shashikant Madrewar",
        "division": "CS_B",
        "batch": "B1",
        "email": "isha.1251070747@acadpulse.edu",
        "attendance": 85.2,
        "marks": {
            "DS": {
                "mse": 22.5,
                "ese": 35.1,
                "lab": 17.2,
                "proj": 16.7
            },
            "LDM": {
                "mse": 22.1,
                "ese": 34.0,
                "lab": 17.2,
                "proj": 16.7
            },
            "OOP": {
                "mse": 21.4,
                "ese": 33.2,
                "lab": 16.6,
                "proj": 16.1
            },
            "DBMS": {
                "mse": 22.5,
                "ese": 34.6,
                "lab": 17.2,
                "proj": 16.7
            },
            "DM": {
                "mse": 22.7,
                "ese": 34.7,
                "lab": 17.2,
                "proj": 16.7
            },
            "CTC": {
                "mse": 24.3,
                "ese": 37.4,
                "lab": 18.5,
                "proj": 18.0
            },
            "RAD": {
                "mse": 22.6,
                "ese": 34.9,
                "lab": 17.4,
                "proj": 16.9
            }
        }
    },
    {
        "prn": "1251070150",
        "roll_no": "313",
        "name": "Harshwardhan Mukund Pawar",
        "division": "CS_C",
        "batch": "C1",
        "email": "harshwardhan.1251070150@acadpulse.edu",
        "attendance": 87.0,
        "marks": {
            "DS": {
                "mse": 21.8,
                "ese": 34.9,
                "lab": 16.6,
                "proj": 17.1
            },
            "LDM": {
                "mse": 21.4,
                "ese": 33.9,
                "lab": 16.6,
                "proj": 17.1
            },
            "OOP": {
                "mse": 20.7,
                "ese": 33.1,
                "lab": 16.0,
                "proj": 16.5
            },
            "DBMS": {
                "mse": 20.3,
                "ese": 32.4,
                "lab": 15.7,
                "proj": 16.2
            },
            "DM": {
                "mse": 22.0,
                "ese": 34.6,
                "lab": 16.6,
                "proj": 17.1
            },
            "CTC": {
                "mse": 24.1,
                "ese": 37.9,
                "lab": 18.2,
                "proj": 18.7
            },
            "RAD": {
                "mse": 20.9,
                "ese": 33.4,
                "lab": 16.2,
                "proj": 16.7
            }
        }
    },
    {
        "prn": "1251070662",
        "roll_no": "413",
        "name": "Hatwar Nayan Ramprakash",
        "division": "CS_D",
        "batch": "D1",
        "email": "nayan.1251070662@acadpulse.edu",
        "attendance": 83.8,
        "marks": {
            "DS": {
                "mse": 21.2,
                "ese": 34.7,
                "lab": 16.1,
                "proj": 16.1
            },
            "LDM": {
                "mse": 20.8,
                "ese": 33.7,
                "lab": 16.1,
                "proj": 16.1
            },
            "OOP": {
                "mse": 22.1,
                "ese": 35.7,
                "lab": 16.7,
                "proj": 16.7
            },
            "DBMS": {
                "mse": 19.9,
                "ese": 32.5,
                "lab": 15.3,
                "proj": 15.3
            },
            "DM": {
                "mse": 21.4,
                "ese": 34.4,
                "lab": 16.1,
                "proj": 16.1
            },
            "CTC": {
                "mse": 23.7,
                "ese": 38.1,
                "lab": 17.8,
                "proj": 17.8
            },
            "RAD": {
                "mse": 23.0,
                "ese": 37.0,
                "lab": 17.3,
                "proj": 17.3
            }
        }
    },
    {
        "prn": "1251070493",
        "roll_no": "513",
        "name": "Swapnil Jajgekar",
        "division": "CS_E",
        "batch": "E1",
        "email": "swapnil.1251070493@acadpulse.edu",
        "attendance": 85.6,
        "marks": {
            "DS": {
                "mse": 20.6,
                "ese": 34.5,
                "lab": 17.0,
                "proj": 16.5
            },
            "LDM": {
                "mse": 20.2,
                "ese": 33.5,
                "lab": 17.0,
                "proj": 16.5
            },
            "OOP": {
                "mse": 20.2,
                "ese": 33.7,
                "lab": 16.9,
                "proj": 16.4
            },
            "DBMS": {
                "mse": 19.1,
                "ese": 32.0,
                "lab": 16.1,
                "proj": 15.6
            },
            "DM": {
                "mse": 20.8,
                "ese": 34.2,
                "lab": 17.0,
                "proj": 16.5
            },
            "CTC": {
                "mse": 21.8,
                "ese": 36.1,
                "lab": 18.0,
                "proj": 17.5
            },
            "RAD": {
                "mse": 21.9,
                "ese": 36.1,
                "lab": 18.0,
                "proj": 17.4
            }
        }
    },
    {
        "prn": "1251070047",
        "roll_no": "114",
        "name": "Shivam Premsing Jamadar",
        "division": "CS_A",
        "batch": "A2",
        "email": "shivam.1251070047@acadpulse.edu",
        "attendance": 82.4,
        "marks": {
            "DS": {
                "mse": 22.0,
                "ese": 34.3,
                "lab": 16.5,
                "proj": 17.0
            },
            "LDM": {
                "mse": 21.6,
                "ese": 33.3,
                "lab": 16.5,
                "proj": 17.0
            },
            "OOP": {
                "mse": 21.7,
                "ese": 33.5,
                "lab": 16.4,
                "proj": 16.9
            },
            "DBMS": {
                "mse": 22.2,
                "ese": 34.2,
                "lab": 16.6,
                "proj": 17.1
            },
            "DM": {
                "mse": 22.2,
                "ese": 34.0,
                "lab": 16.5,
                "proj": 17.0
            },
            "CTC": {
                "mse": 22.5,
                "ese": 34.9,
                "lab": 17.0,
                "proj": 17.6
            },
            "RAD": {
                "mse": 23.6,
                "ese": 36.3,
                "lab": 17.6,
                "proj": 18.1
            }
        }
    },
    {
        "prn": "1251070494",
        "roll_no": "214",
        "name": "Shravani Dnyanoba Kale",
        "division": "CS_B",
        "batch": "B2",
        "email": "shravani.1251070494@acadpulse.edu",
        "attendance": 84.3,
        "marks": {
            "DS": {
                "mse": 21.4,
                "ese": 34.1,
                "lab": 15.9,
                "proj": 15.9
            },
            "LDM": {
                "mse": 21.0,
                "ese": 33.1,
                "lab": 15.9,
                "proj": 15.9
            },
            "OOP": {
                "mse": 23.0,
                "ese": 36.1,
                "lab": 17.0,
                "proj": 17.0
            },
            "DBMS": {
                "mse": 19.6,
                "ese": 31.2,
                "lab": 14.8,
                "proj": 14.8
            },
            "DM": {
                "mse": 21.6,
                "ese": 33.8,
                "lab": 15.9,
                "proj": 15.9
            },
            "CTC": {
                "mse": 21.9,
                "ese": 34.6,
                "lab": 16.4,
                "proj": 16.4
            },
            "RAD": {
                "mse": 21.2,
                "ese": 33.6,
                "lab": 15.9,
                "proj": 15.9
            }
        }
    },
    {
        "prn": "1251070282",
        "roll_no": "314",
        "name": "Ayush Shailesh Jadhav",
        "division": "CS_C",
        "batch": "C2",
        "email": "ayush.1251070282@acadpulse.edu",
        "attendance": 86.1,
        "marks": {
            "DS": {
                "mse": 20.7,
                "ese": 33.9,
                "lab": 16.9,
                "proj": 16.4
            },
            "LDM": {
                "mse": 20.3,
                "ese": 32.9,
                "lab": 16.9,
                "proj": 16.4
            },
            "OOP": {
                "mse": 19.3,
                "ese": 31.7,
                "lab": 16.2,
                "proj": 15.7
            },
            "DBMS": {
                "mse": 19.7,
                "ese": 32.1,
                "lab": 16.3,
                "proj": 15.8
            },
            "DM": {
                "mse": 20.9,
                "ese": 33.6,
                "lab": 16.9,
                "proj": 16.4
            },
            "CTC": {
                "mse": 22.7,
                "ese": 36.5,
                "lab": 18.3,
                "proj": 17.8
            },
            "RAD": {
                "mse": 22.0,
                "ese": 35.5,
                "lab": 17.9,
                "proj": 17.3
            }
        }
    },
    {
        "prn": "1251070152",
        "roll_no": "414",
        "name": "Tanmay Dattatray Kachare",
        "division": "CS_D",
        "batch": "D2",
        "email": "tanmay.1251070152@acadpulse.edu",
        "attendance": 82.9,
        "marks": {
            "DS": {
                "mse": 20.1,
                "ese": 33.7,
                "lab": 16.3,
                "proj": 16.8
            },
            "LDM": {
                "mse": 19.7,
                "ese": 32.7,
                "lab": 16.3,
                "proj": 16.8
            },
            "OOP": {
                "mse": 21.5,
                "ese": 35.3,
                "lab": 17.2,
                "proj": 17.7
            },
            "DBMS": {
                "mse": 19.3,
                "ese": 32.2,
                "lab": 15.8,
                "proj": 16.3
            },
            "DM": {
                "mse": 20.3,
                "ese": 33.4,
                "lab": 16.3,
                "proj": 16.8
            },
            "CTC": {
                "mse": 20.3,
                "ese": 33.9,
                "lab": 16.7,
                "proj": 17.2
            },
            "RAD": {
                "mse": 21.9,
                "ese": 36.0,
                "lab": 17.5,
                "proj": 18.1
            }
        }
    },
    {
        "prn": "1251070014",
        "roll_no": "514",
        "name": "Rohan Deshmukh",
        "division": "CS_E",
        "batch": "E2",
        "email": "rohan.deshmukh@acadpulse.edu",
        "attendance": 84.7,
        "marks": {
            "DS": {
                "mse": 21.5,
                "ese": 33.5,
                "lab": 15.8,
                "proj": 15.8
            },
            "LDM": {
                "mse": 21.1,
                "ese": 32.5,
                "lab": 15.8,
                "proj": 15.8
            },
            "OOP": {
                "mse": 21.1,
                "ese": 32.7,
                "lab": 15.7,
                "proj": 15.7
            },
            "DBMS": {
                "mse": 19.7,
                "ese": 30.6,
                "lab": 14.7,
                "proj": 14.7
            },
            "DM": {
                "mse": 21.7,
                "ese": 33.2,
                "lab": 15.8,
                "proj": 15.8
            },
            "CTC": {
                "mse": 21.8,
                "ese": 33.7,
                "lab": 16.1,
                "proj": 16.1
            },
            "RAD": {
                "mse": 21.3,
                "ese": 33.0,
                "lab": 15.8,
                "proj": 15.8
            }
        }
    },
    {
        "prn": "1251070021",
        "roll_no": "115",
        "name": "Pooja Kulkarni",
        "division": "CS_A",
        "batch": "A3",
        "email": "pooja.kulkarni@acadpulse.edu",
        "attendance": 81.6,
        "marks": {
            "DS": {
                "mse": 20.9,
                "ese": 33.3,
                "lab": 16.7,
                "proj": 16.2
            },
            "LDM": {
                "mse": 20.5,
                "ese": 32.3,
                "lab": 16.7,
                "proj": 16.2
            },
            "OOP": {
                "mse": 21.0,
                "ese": 33.2,
                "lab": 16.9,
                "proj": 16.4
            },
            "DBMS": {
                "mse": 19.1,
                "ese": 30.4,
                "lab": 15.6,
                "proj": 15.1
            },
            "DM": {
                "mse": 21.1,
                "ese": 33.0,
                "lab": 16.7,
                "proj": 16.2
            },
            "CTC": {
                "mse": 20.4,
                "ese": 32.4,
                "lab": 16.6,
                "proj": 16.1
            },
            "RAD": {
                "mse": 22.7,
                "ese": 35.6,
                "lab": 18.0,
                "proj": 17.4
            }
        }
    },
    {
        "prn": "1251070035",
        "roll_no": "215",
        "name": "Tanvi Shinde",
        "division": "CS_B",
        "batch": "B3",
        "email": "tanvi.shinde@acadpulse.edu",
        "attendance": 83.4,
        "marks": {
            "DS": {
                "mse": 20.2,
                "ese": 33.1,
                "lab": 16.1,
                "proj": 16.6
            },
            "LDM": {
                "mse": 19.8,
                "ese": 32.1,
                "lab": 16.1,
                "proj": 16.6
            },
            "OOP": {
                "mse": 19.8,
                "ese": 32.3,
                "lab": 16.0,
                "proj": 16.5
            },
            "DBMS": {
                "mse": 20.7,
                "ese": 33.4,
                "lab": 16.4,
                "proj": 16.9
            },
            "DM": {
                "mse": 20.4,
                "ese": 32.8,
                "lab": 16.1,
                "proj": 16.6
            },
            "CTC": {
                "mse": 19.9,
                "ese": 32.5,
                "lab": 16.2,
                "proj": 16.7
            },
            "RAD": {
                "mse": 22.0,
                "ese": 35.4,
                "lab": 17.3,
                "proj": 17.8
            }
        }
    },
    {
        "prn": "1251070042",
        "roll_no": "315",
        "name": "Amit Patil",
        "division": "CS_C",
        "batch": "C3",
        "email": "amit.patil@acadpulse.edu",
        "attendance": 64.0,
        "marks": {
            "DS": {
                "mse": 11.5,
                "ese": 19.0,
                "lab": 10.0,
                "proj": 11.0
            },
            "LDM": {
                "mse": 12.0,
                "ese": 20.5,
                "lab": 11.0,
                "proj": 11.5
            },
            "OOP": {
                "mse": 12.0,
                "ese": 20.0,
                "lab": 10.8,
                "proj": 11.5
            },
            "DBMS": {
                "mse": 11.8,
                "ese": 19.6,
                "lab": 10.6,
                "proj": 11.2
            },
            "DM": {
                "mse": 13.0,
                "ese": 21.0,
                "lab": 11.5,
                "proj": 12.0
            },
            "CTC": {
                "mse": 11.3,
                "ese": 19.1,
                "lab": 10.5,
                "proj": 11.2
            },
            "RAD": {
                "mse": 11.0,
                "ese": 18.7,
                "lab": 10.3,
                "proj": 10.9
            }
        }
    },
    {
        "prn": "1251070058",
        "roll_no": "415",
        "name": "Neha Joshi",
        "division": "CS_D",
        "batch": "D3",
        "email": "neha.joshi@acadpulse.edu",
        "attendance": 67.5,
        "marks": {
            "DS": {
                "mse": 13.5,
                "ese": 21.0,
                "lab": 11.0,
                "proj": 11.0
            },
            "LDM": {
                "mse": 12.0,
                "ese": 20.5,
                "lab": 11.0,
                "proj": 11.5
            },
            "OOP": {
                "mse": 14.5,
                "ese": 23.1,
                "lab": 12.2,
                "proj": 12.5
            },
            "DBMS": {
                "mse": 14.0,
                "ese": 22.4,
                "lab": 11.8,
                "proj": 12.1
            },
            "DM": {
                "mse": 13.0,
                "ese": 21.0,
                "lab": 11.5,
                "proj": 12.0
            },
            "CTC": {
                "mse": 12.0,
                "ese": 19.8,
                "lab": 10.8,
                "proj": 11.2
            },
            "RAD": {
                "mse": 12.0,
                "ese": 19.7,
                "lab": 10.8,
                "proj": 11.1
            }
        }
    },
    {
        "prn": "1251070063",
        "roll_no": "515",
        "name": "Varun Kadam",
        "division": "CS_E",
        "batch": "E3",
        "email": "varun.kadam@acadpulse.edu",
        "attendance": 71.0,
        "marks": {
            "DS": {
                "mse": 11.5,
                "ese": 23.0,
                "lab": 10.0,
                "proj": 11.0
            },
            "LDM": {
                "mse": 12.0,
                "ese": 20.5,
                "lab": 11.0,
                "proj": 11.5
            },
            "OOP": {
                "mse": 13.0,
                "ese": 22.8,
                "lab": 11.4,
                "proj": 12.1
            },
            "DBMS": {
                "mse": 13.5,
                "ese": 23.4,
                "lab": 11.6,
                "proj": 12.3
            },
            "DM": {
                "mse": 13.0,
                "ese": 21.0,
                "lab": 11.5,
                "proj": 12.0
            },
            "CTC": {
                "mse": 11.3,
                "ese": 20.5,
                "lab": 10.5,
                "proj": 11.2
            },
            "RAD": {
                "mse": 11.0,
                "ese": 20.0,
                "lab": 10.3,
                "proj": 10.9
            }
        }
    },
    {
        "prn": "1251070801",
        "roll_no": "116",
        "name": "Aarav Deshpande",
        "division": "CS_A",
        "batch": "A1",
        "email": "aarav.1251070801@acadpulse.edu",
        "attendance": 88.5,
        "marks": {
            "DS": {
                "mse": 21.1,
                "ese": 36.5,
                "lab": 15.4,
                "proj": 15.8
            },
            "LDM": {
                "mse": 21.1,
                "ese": 36.5,
                "lab": 15.4,
                "proj": 15.8
            },
            "OOP": {
                "mse": 22.3,
                "ese": 38.3,
                "lab": 16.2,
                "proj": 16.6
            },
            "DBMS": {
                "mse": 19.9,
                "ese": 34.7,
                "lab": 14.6,
                "proj": 15.0
            },
            "DM": {
                "mse": 21.1,
                "ese": 36.5,
                "lab": 15.4,
                "proj": 15.8
            },
            "CTC": {
                "mse": 21.9,
                "ese": 38.0,
                "lab": 16.0,
                "proj": 16.4
            },
            "RAD": {
                "mse": 20.7,
                "ese": 36.2,
                "lab": 15.3,
                "proj": 15.7
            }
        }
    },
    {
        "prn": "1251070802",
        "roll_no": "216",
        "name": "Ishaan Kulkarni",
        "division": "CS_B",
        "batch": "B1",
        "email": "ishaan.1251070802@acadpulse.edu",
        "attendance": 84.0,
        "marks": {
            "DS": {
                "mse": 19.8,
                "ese": 34.2,
                "lab": 14.4,
                "proj": 14.8
            },
            "LDM": {
                "mse": 19.8,
                "ese": 34.2,
                "lab": 14.4,
                "proj": 14.8
            },
            "OOP": {
                "mse": 21.5,
                "ese": 36.6,
                "lab": 15.4,
                "proj": 15.8
            },
            "DBMS": {
                "mse": 20.4,
                "ese": 34.9,
                "lab": 14.7,
                "proj": 15.1
            },
            "DM": {
                "mse": 19.8,
                "ese": 34.2,
                "lab": 14.4,
                "proj": 14.8
            },
            "CTC": {
                "mse": 19.3,
                "ese": 33.8,
                "lab": 14.2,
                "proj": 14.6
            },
            "RAD": {
                "mse": 21.6,
                "ese": 37.0,
                "lab": 15.6,
                "proj": 16.0
            }
        }
    },
    {
        "prn": "1251070803",
        "roll_no": "316",
        "name": "Riya Patwardhan",
        "division": "CS_C",
        "batch": "C1",
        "email": "riya.1251070803@acadpulse.edu",
        "attendance": 92.0,
        "marks": {
            "DS": {
                "mse": 22.4,
                "ese": 38.8,
                "lab": 16.3,
                "proj": 16.8
            },
            "LDM": {
                "mse": 22.4,
                "ese": 38.8,
                "lab": 16.3,
                "proj": 16.8
            },
            "OOP": {
                "mse": 23.1,
                "ese": 39.9,
                "lab": 16.8,
                "proj": 17.3
            },
            "DBMS": {
                "mse": 22.4,
                "ese": 38.8,
                "lab": 16.3,
                "proj": 16.8
            },
            "DM": {
                "mse": 22.4,
                "ese": 38.8,
                "lab": 16.3,
                "proj": 16.8
            },
            "CTC": {
                "mse": 22.5,
                "ese": 39.3,
                "lab": 16.5,
                "proj": 17.0
            },
            "RAD": {
                "mse": 23.1,
                "ese": 40.0,
                "lab": 16.8,
                "proj": 17.3
            }
        }
    },
    {
        "prn": "1251070805",
        "roll_no": "416",
        "name": "Kunal Bhosale",
        "division": "CS_D",
        "batch": "D1",
        "email": "kunal.1251070805@acadpulse.edu",
        "attendance": 68.5,
        "marks": {
            "DS": {
                "mse": 13.6,
                "ese": 23.6,
                "lab": 9.9,
                "proj": 10.2
            },
            "LDM": {
                "mse": 13.6,
                "ese": 23.6,
                "lab": 9.9,
                "proj": 10.2
            },
            "OOP": {
                "mse": 14.7,
                "ese": 25.2,
                "lab": 10.6,
                "proj": 10.9
            },
            "DBMS": {
                "mse": 13.5,
                "ese": 23.4,
                "lab": 9.8,
                "proj": 10.1
            },
            "DM": {
                "mse": 13.6,
                "ese": 23.6,
                "lab": 9.9,
                "proj": 10.2
            },
            "CTC": {
                "mse": 15.8,
                "ese": 26.9,
                "lab": 11.3,
                "proj": 11.6
            },
            "RAD": {
                "mse": 15.5,
                "ese": 26.4,
                "lab": 11.1,
                "proj": 11.4
            }
        }
    },
    {
        "prn": "1251070806",
        "roll_no": "516",
        "name": "Niharika Sawant",
        "division": "CS_E",
        "batch": "E1",
        "email": "niharika.1251070806@acadpulse.edu",
        "attendance": 90.0,
        "marks": {
            "DS": {
                "mse": 21.6,
                "ese": 37.2,
                "lab": 15.7,
                "proj": 16.2
            },
            "LDM": {
                "mse": 21.6,
                "ese": 37.2,
                "lab": 15.7,
                "proj": 16.2
            },
            "OOP": {
                "mse": 22.1,
                "ese": 37.9,
                "lab": 16.0,
                "proj": 16.5
            },
            "DBMS": {
                "mse": 20.6,
                "ese": 35.8,
                "lab": 15.1,
                "proj": 15.6
            },
            "DM": {
                "mse": 21.6,
                "ese": 37.2,
                "lab": 15.7,
                "proj": 16.2
            },
            "CTC": {
                "mse": 21.4,
                "ese": 37.3,
                "lab": 15.7,
                "proj": 16.3
            },
            "RAD": {
                "mse": 21.5,
                "ese": 37.3,
                "lab": 15.7,
                "proj": 16.2
            }
        }
    },
    {
        "prn": "1251070807",
        "roll_no": "117",
        "name": "Devansh Shinde",
        "division": "CS_A",
        "batch": "A2",
        "email": "devansh.1251070807@acadpulse.edu",
        "attendance": 81.5,
        "marks": {
            "DS": {
                "mse": 18.7,
                "ese": 32.3,
                "lab": 13.6,
                "proj": 14.0
            },
            "LDM": {
                "mse": 18.7,
                "ese": 32.3,
                "lab": 13.6,
                "proj": 14.0
            },
            "OOP": {
                "mse": 20.1,
                "ese": 34.4,
                "lab": 14.5,
                "proj": 14.9
            },
            "DBMS": {
                "mse": 18.8,
                "ese": 32.3,
                "lab": 13.6,
                "proj": 14.0
            },
            "DM": {
                "mse": 18.7,
                "ese": 32.3,
                "lab": 13.6,
                "proj": 14.0
            },
            "CTC": {
                "mse": 18.9,
                "ese": 32.9,
                "lab": 13.8,
                "proj": 14.3
            },
            "RAD": {
                "mse": 18.8,
                "ese": 32.6,
                "lab": 13.7,
                "proj": 14.1
            }
        }
    },
    {
        "prn": "1251070808",
        "roll_no": "217",
        "name": "Pranjal More",
        "division": "CS_B",
        "batch": "B2",
        "email": "pranjal.1251070808@acadpulse.edu",
        "attendance": 86.0,
        "marks": {
            "DS": {
                "mse": 20.5,
                "ese": 35.3,
                "lab": 14.9,
                "proj": 15.3
            },
            "LDM": {
                "mse": 20.5,
                "ese": 35.3,
                "lab": 14.9,
                "proj": 15.3
            },
            "OOP": {
                "mse": 21.5,
                "ese": 36.7,
                "lab": 15.5,
                "proj": 15.9
            },
            "DBMS": {
                "mse": 19.8,
                "ese": 34.2,
                "lab": 14.5,
                "proj": 14.8
            },
            "DM": {
                "mse": 20.5,
                "ese": 35.3,
                "lab": 14.9,
                "proj": 15.3
            },
            "CTC": {
                "mse": 21.3,
                "ese": 36.7,
                "lab": 15.5,
                "proj": 15.9
            },
            "RAD": {
                "mse": 20.9,
                "ese": 36.0,
                "lab": 15.2,
                "proj": 15.6
            }
        }
    },
    {
        "prn": "1251070809",
        "roll_no": "317",
        "name": "Siddhant Pawar",
        "division": "CS_C",
        "batch": "C2",
        "email": "siddhant.1251070809@acadpulse.edu",
        "attendance": 71.0,
        "marks": {
            "DS": {
                "mse": 14.3,
                "ese": 24.7,
                "lab": 10.4,
                "proj": 10.7
            },
            "LDM": {
                "mse": 14.3,
                "ese": 24.7,
                "lab": 10.4,
                "proj": 10.7
            },
            "OOP": {
                "mse": 13.2,
                "ese": 23.2,
                "lab": 9.8,
                "proj": 10.1
            },
            "DBMS": {
                "mse": 14.2,
                "ese": 24.5,
                "lab": 10.3,
                "proj": 10.6
            },
            "DM": {
                "mse": 14.3,
                "ese": 24.7,
                "lab": 10.4,
                "proj": 10.7
            },
            "CTC": {
                "mse": 14.0,
                "ese": 24.5,
                "lab": 10.3,
                "proj": 10.6
            },
            "RAD": {
                "mse": 14.2,
                "ese": 24.7,
                "lab": 10.4,
                "proj": 10.7
            }
        }
    },
    {
        "prn": "1251070810",
        "roll_no": "417",
        "name": "Mihika Gadkari",
        "division": "CS_D",
        "batch": "D2",
        "email": "mihika.1251070810@acadpulse.edu",
        "attendance": 79.0,
        "marks": {
            "DS": {
                "mse": 17.2,
                "ese": 29.6,
                "lab": 12.5,
                "proj": 12.9
            },
            "LDM": {
                "mse": 17.2,
                "ese": 29.6,
                "lab": 12.5,
                "proj": 12.9
            },
            "OOP": {
                "mse": 16.6,
                "ese": 28.8,
                "lab": 12.2,
                "proj": 12.6
            },
            "DBMS": {
                "mse": 16.0,
                "ese": 27.9,
                "lab": 11.8,
                "proj": 12.2
            },
            "DM": {
                "mse": 17.2,
                "ese": 29.6,
                "lab": 12.5,
                "proj": 12.9
            },
            "CTC": {
                "mse": 19.3,
                "ese": 32.8,
                "lab": 13.9,
                "proj": 14.3
            },
            "RAD": {
                "mse": 16.2,
                "ese": 28.4,
                "lab": 12.0,
                "proj": 12.4
            }
        }
    },
    {
        "prn": "1251070811",
        "roll_no": "517",
        "name": "Omkar Chavan",
        "division": "CS_E",
        "batch": "E2",
        "email": "omkar.1251070811@acadpulse.edu",
        "attendance": 94.0,
        "marks": {
            "DS": {
                "mse": 23.1,
                "ese": 39.9,
                "lab": 16.8,
                "proj": 17.3
            },
            "LDM": {
                "mse": 23.1,
                "ese": 39.9,
                "lab": 16.8,
                "proj": 17.3
            },
            "OOP": {
                "mse": 24.3,
                "ese": 41.7,
                "lab": 17.6,
                "proj": 18.1
            },
            "DBMS": {
                "mse": 21.4,
                "ese": 37.4,
                "lab": 15.7,
                "proj": 16.2
            },
            "DM": {
                "mse": 23.1,
                "ese": 39.9,
                "lab": 16.8,
                "proj": 17.3
            },
            "CTC": {
                "mse": 24.5,
                "ese": 42.2,
                "lab": 17.8,
                "proj": 18.3
            },
            "RAD": {
                "mse": 23.8,
                "ese": 41.1,
                "lab": 17.3,
                "proj": 17.8
            }
        }
    },
    {
        "prn": "1251070812",
        "roll_no": "118",
        "name": "Anvi Rajguru",
        "division": "CS_A",
        "batch": "A3",
        "email": "anvi.1251070812@acadpulse.edu",
        "attendance": 85.0,
        "marks": {
            "DS": {
                "mse": 20.0,
                "ese": 34.6,
                "lab": 14.6,
                "proj": 15.0
            },
            "LDM": {
                "mse": 20.0,
                "ese": 34.6,
                "lab": 14.6,
                "proj": 15.0
            },
            "OOP": {
                "mse": 19.7,
                "ese": 34.2,
                "lab": 14.4,
                "proj": 14.8
            },
            "DBMS": {
                "mse": 20.3,
                "ese": 35.0,
                "lab": 14.8,
                "proj": 15.2
            },
            "DM": {
                "mse": 20.0,
                "ese": 34.6,
                "lab": 14.6,
                "proj": 15.0
            },
            "CTC": {
                "mse": 21.2,
                "ese": 36.7,
                "lab": 15.5,
                "proj": 15.9
            },
            "RAD": {
                "mse": 21.9,
                "ese": 37.4,
                "lab": 15.8,
                "proj": 16.2
            }
        }
    },
    {
        "prn": "1251070813",
        "roll_no": "218",
        "name": "Samarth Patki",
        "division": "CS_B",
        "batch": "B3",
        "email": "samarth.1251070813@acadpulse.edu",
        "attendance": 77.5,
        "marks": {
            "DS": {
                "mse": 16.7,
                "ese": 28.9,
                "lab": 12.2,
                "proj": 12.5
            },
            "LDM": {
                "mse": 16.7,
                "ese": 28.9,
                "lab": 12.2,
                "proj": 12.5
            },
            "OOP": {
                "mse": 16.9,
                "ese": 29.2,
                "lab": 12.3,
                "proj": 12.6
            },
            "DBMS": {
                "mse": 15.5,
                "ese": 27.2,
                "lab": 11.5,
                "proj": 11.8
            },
            "DM": {
                "mse": 16.7,
                "ese": 28.9,
                "lab": 12.2,
                "proj": 12.5
            },
            "CTC": {
                "mse": 18.8,
                "ese": 32.1,
                "lab": 13.6,
                "proj": 13.9
            },
            "RAD": {
                "mse": 17.7,
                "ese": 30.5,
                "lab": 12.9,
                "proj": 13.2
            }
        }
    },
    {
        "prn": "1251070814",
        "roll_no": "318",
        "name": "Yashasvi Kelkar",
        "division": "CS_C",
        "batch": "C3",
        "email": "yashasvi.1251070814@acadpulse.edu",
        "attendance": 66.0,
        "marks": {
            "DS": {
                "mse": 13.0,
                "ese": 22.4,
                "lab": 9.4,
                "proj": 9.7
            },
            "LDM": {
                "mse": 13.0,
                "ese": 22.4,
                "lab": 9.4,
                "proj": 9.7
            },
            "OOP": {
                "mse": 14.4,
                "ese": 24.4,
                "lab": 10.2,
                "proj": 10.5
            },
            "DBMS": {
                "mse": 11.9,
                "ese": 20.8,
                "lab": 8.7,
                "proj": 9.0
            },
            "DM": {
                "mse": 13.0,
                "ese": 22.4,
                "lab": 9.4,
                "proj": 9.7
            },
            "CTC": {
                "mse": 14.2,
                "ese": 24.2,
                "lab": 10.2,
                "proj": 10.5
            },
            "RAD": {
                "mse": 12.6,
                "ese": 22.0,
                "lab": 9.2,
                "proj": 9.5
            }
        }
    },
    {
        "prn": "1251070816",
        "roll_no": "418",
        "name": "Aditi Phadke",
        "division": "CS_D",
        "batch": "D3",
        "email": "aditi.1251070816@acadpulse.edu",
        "attendance": 91.5,
        "marks": {
            "DS": {
                "mse": 22.0,
                "ese": 38.0,
                "lab": 16.0,
                "proj": 16.5
            },
            "LDM": {
                "mse": 22.0,
                "ese": 38.0,
                "lab": 16.0,
                "proj": 16.5
            },
            "OOP": {
                "mse": 20.7,
                "ese": 36.3,
                "lab": 15.3,
                "proj": 15.8
            },
            "DBMS": {
                "mse": 20.3,
                "ese": 35.5,
                "lab": 14.9,
                "proj": 15.4
            },
            "DM": {
                "mse": 22.0,
                "ese": 38.0,
                "lab": 16.0,
                "proj": 16.5
            },
            "CTC": {
                "mse": 24.1,
                "ese": 41.3,
                "lab": 17.4,
                "proj": 17.9
            },
            "RAD": {
                "mse": 23.4,
                "ese": 40.2,
                "lab": 16.9,
                "proj": 17.4
            }
        }
    },
    {
        "prn": "1251070817",
        "roll_no": "518",
        "name": "Harshvardhan Rane",
        "division": "CS_E",
        "batch": "E3",
        "email": "harshvardhan.1251070817@acadpulse.edu",
        "attendance": 74.0,
        "marks": {
            "DS": {
                "mse": 15.4,
                "ese": 26.6,
                "lab": 11.2,
                "proj": 11.5
            },
            "LDM": {
                "mse": 15.4,
                "ese": 26.6,
                "lab": 11.2,
                "proj": 11.5
            },
            "OOP": {
                "mse": 14.6,
                "ese": 25.5,
                "lab": 10.7,
                "proj": 11.0
            },
            "DBMS": {
                "mse": 16.0,
                "ese": 27.4,
                "lab": 11.5,
                "proj": 11.8
            },
            "DM": {
                "mse": 15.4,
                "ese": 26.6,
                "lab": 11.2,
                "proj": 11.5
            },
            "CTC": {
                "mse": 17.4,
                "ese": 29.7,
                "lab": 12.5,
                "proj": 12.8
            },
            "RAD": {
                "mse": 16.4,
                "ese": 28.1,
                "lab": 11.8,
                "proj": 12.1
            }
        }
    },
    {
        "prn": "1251070818",
        "roll_no": "119",
        "name": "Gauri Marathe",
        "division": "CS_A",
        "batch": "A1",
        "email": "gauri.1251070818@acadpulse.edu",
        "attendance": 87.5,
        "marks": {
            "DS": {
                "mse": 20.9,
                "ese": 36.1,
                "lab": 15.2,
                "proj": 15.7
            },
            "LDM": {
                "mse": 20.9,
                "ese": 36.1,
                "lab": 15.2,
                "proj": 15.7
            },
            "OOP": {
                "mse": 21.9,
                "ese": 37.5,
                "lab": 15.8,
                "proj": 16.3
            },
            "DBMS": {
                "mse": 21.7,
                "ese": 37.1,
                "lab": 15.6,
                "proj": 16.1
            },
            "DM": {
                "mse": 20.9,
                "ese": 36.1,
                "lab": 15.2,
                "proj": 15.7
            },
            "CTC": {
                "mse": 22.7,
                "ese": 39.0,
                "lab": 16.4,
                "proj": 16.9
            },
            "RAD": {
                "mse": 20.8,
                "ese": 36.1,
                "lab": 15.2,
                "proj": 15.7
            }
        }
    },
    {
        "prn": "1251070819",
        "roll_no": "219",
        "name": "Nakul Vaidya",
        "division": "CS_B",
        "batch": "B1",
        "email": "nakul.1251070819@acadpulse.edu",
        "attendance": 80.5,
        "marks": {
            "DS": {
                "mse": 18.0,
                "ese": 31.2,
                "lab": 13.1,
                "proj": 13.5
            },
            "LDM": {
                "mse": 18.0,
                "ese": 31.2,
                "lab": 13.1,
                "proj": 13.5
            },
            "OOP": {
                "mse": 17.7,
                "ese": 30.8,
                "lab": 12.9,
                "proj": 13.3
            },
            "DBMS": {
                "mse": 17.3,
                "ese": 30.2,
                "lab": 12.7,
                "proj": 13.1
            },
            "DM": {
                "mse": 18.0,
                "ese": 31.2,
                "lab": 13.1,
                "proj": 13.5
            },
            "CTC": {
                "mse": 18.9,
                "ese": 32.8,
                "lab": 13.8,
                "proj": 14.2
            },
            "RAD": {
                "mse": 18.0,
                "ese": 31.4,
                "lab": 13.2,
                "proj": 13.6
            }
        }
    },
    {
        "prn": "1251070820",
        "roll_no": "319",
        "name": "Sakshi Kamble",
        "division": "CS_C",
        "batch": "C1",
        "email": "sakshi.1251070820@acadpulse.edu",
        "attendance": 69.5,
        "marks": {
            "DS": {
                "mse": 14.1,
                "ese": 24.3,
                "lab": 10.2,
                "proj": 10.6
            },
            "LDM": {
                "mse": 14.1,
                "ese": 24.3,
                "lab": 10.2,
                "proj": 10.6
            },
            "OOP": {
                "mse": 15.7,
                "ese": 26.6,
                "lab": 11.2,
                "proj": 11.6
            },
            "DBMS": {
                "mse": 13.0,
                "ese": 22.7,
                "lab": 9.5,
                "proj": 9.9
            },
            "DM": {
                "mse": 14.1,
                "ese": 24.3,
                "lab": 10.2,
                "proj": 10.6
            },
            "CTC": {
                "mse": 15.8,
                "ese": 26.9,
                "lab": 11.3,
                "proj": 11.7
            },
            "RAD": {
                "mse": 13.0,
                "ese": 22.9,
                "lab": 9.6,
                "proj": 10.0
            }
        }
    },
    {
        "prn": "1251070821",
        "roll_no": "419",
        "name": "Parth Kulkarni",
        "division": "CS_D",
        "batch": "D1",
        "email": "parth.1251070821@acadpulse.edu",
        "attendance": 93.0,
        "marks": {
            "DS": {
                "mse": 22.7,
                "ese": 39.1,
                "lab": 16.5,
                "proj": 17.0
            },
            "LDM": {
                "mse": 22.7,
                "ese": 39.1,
                "lab": 16.5,
                "proj": 17.0
            },
            "OOP": {
                "mse": 21.9,
                "ese": 38.1,
                "lab": 16.1,
                "proj": 16.6
            },
            "DBMS": {
                "mse": 21.7,
                "ese": 37.7,
                "lab": 15.9,
                "proj": 16.4
            },
            "DM": {
                "mse": 22.7,
                "ese": 39.1,
                "lab": 16.5,
                "proj": 17.0
            },
            "CTC": {
                "mse": 24.1,
                "ese": 41.4,
                "lab": 17.5,
                "proj": 18.0
            },
            "RAD": {
                "mse": 22.4,
                "ese": 38.9,
                "lab": 16.4,
                "proj": 16.9
            }
        }
    },
    {
        "prn": "1251070822",
        "roll_no": "519",
        "name": "Sharvari Oak",
        "division": "CS_E",
        "batch": "E1",
        "email": "sharvari.1251070822@acadpulse.edu",
        "attendance": 86.5,
        "marks": {
            "DS": {
                "mse": 20.2,
                "ese": 35.0,
                "lab": 14.7,
                "proj": 15.2
            },
            "LDM": {
                "mse": 20.2,
                "ese": 35.0,
                "lab": 14.7,
                "proj": 15.2
            },
            "OOP": {
                "mse": 21.7,
                "ese": 37.1,
                "lab": 15.6,
                "proj": 16.1
            },
            "DBMS": {
                "mse": 18.5,
                "ese": 32.5,
                "lab": 13.7,
                "proj": 14.1
            },
            "DM": {
                "mse": 20.2,
                "ese": 35.0,
                "lab": 14.7,
                "proj": 15.2
            },
            "CTC": {
                "mse": 21.5,
                "ese": 37.1,
                "lab": 15.6,
                "proj": 16.1
            },
            "RAD": {
                "mse": 20.6,
                "ese": 35.7,
                "lab": 15.0,
                "proj": 15.5
            }
        }
    },
    {
        "prn": "1251070823",
        "roll_no": "120",
        "name": "Atharva Apte",
        "division": "CS_A",
        "batch": "A2",
        "email": "atharva.1251070823@acadpulse.edu",
        "attendance": 76.0,
        "marks": {
            "DS": {
                "mse": 16.1,
                "ese": 27.7,
                "lab": 11.7,
                "proj": 12.0
            },
            "LDM": {
                "mse": 16.1,
                "ese": 27.7,
                "lab": 11.7,
                "proj": 12.0
            },
            "OOP": {
                "mse": 17.5,
                "ese": 29.7,
                "lab": 12.6,
                "proj": 12.9
            },
            "DBMS": {
                "mse": 15.2,
                "ese": 26.4,
                "lab": 11.1,
                "proj": 11.4
            },
            "DM": {
                "mse": 16.1,
                "ese": 27.7,
                "lab": 11.7,
                "proj": 12.0
            },
            "CTC": {
                "mse": 15.7,
                "ese": 27.3,
                "lab": 11.5,
                "proj": 11.9
            },
            "RAD": {
                "mse": 16.3,
                "ese": 28.2,
                "lab": 11.9,
                "proj": 12.2
            }
        }
    },
    {
        "prn": "1251070824",
        "roll_no": "220",
        "name": "Swara Paranjape",
        "division": "CS_B",
        "batch": "B2",
        "email": "swara.1251070824@acadpulse.edu",
        "attendance": 65.0,
        "marks": {
            "DS": {
                "mse": 12.8,
                "ese": 22.0,
                "lab": 9.3,
                "proj": 9.6
            },
            "LDM": {
                "mse": 12.8,
                "ese": 22.0,
                "lab": 9.3,
                "proj": 9.6
            },
            "OOP": {
                "mse": 12.4,
                "ese": 21.5,
                "lab": 9.1,
                "proj": 9.4
            },
            "DBMS": {
                "mse": 13.2,
                "ese": 22.5,
                "lab": 9.5,
                "proj": 9.8
            },
            "DM": {
                "mse": 12.8,
                "ese": 22.0,
                "lab": 9.3,
                "proj": 9.6
            },
            "CTC": {
                "mse": 12.2,
                "ese": 21.4,
                "lab": 9.0,
                "proj": 9.3
            },
            "RAD": {
                "mse": 13.4,
                "ese": 23.0,
                "lab": 9.7,
                "proj": 10.0
            }
        }
    },
    {
        "prn": "1251070825",
        "roll_no": "320",
        "name": "Chaitanya Bhave",
        "division": "CS_C",
        "batch": "C2",
        "email": "chaitanya.1251070825@acadpulse.edu",
        "attendance": 83.0,
        "marks": {
            "DS": {
                "mse": 19.1,
                "ese": 33.1,
                "lab": 13.9,
                "proj": 14.4
            },
            "LDM": {
                "mse": 19.1,
                "ese": 33.1,
                "lab": 13.9,
                "proj": 14.4
            },
            "OOP": {
                "mse": 18.8,
                "ese": 32.7,
                "lab": 13.7,
                "proj": 14.2
            },
            "DBMS": {
                "mse": 18.7,
                "ese": 32.4,
                "lab": 13.6,
                "proj": 14.1
            },
            "DM": {
                "mse": 19.1,
                "ese": 33.1,
                "lab": 13.9,
                "proj": 14.4
            },
            "CTC": {
                "mse": 19.6,
                "ese": 34.1,
                "lab": 14.3,
                "proj": 14.8
            },
            "RAD": {
                "mse": 19.4,
                "ese": 33.7,
                "lab": 14.2,
                "proj": 14.7
            }
        }
    },
    {
        "prn": "1251070827",
        "roll_no": "420",
        "name": "Soham Kulkarni",
        "division": "CS_D",
        "batch": "D2",
        "email": "soham.1251070827@acadpulse.edu",
        "attendance": 72.0,
        "marks": {
            "DS": {
                "mse": 14.7,
                "ese": 25.5,
                "lab": 10.7,
                "proj": 11.1
            },
            "LDM": {
                "mse": 14.7,
                "ese": 25.5,
                "lab": 10.7,
                "proj": 11.1
            },
            "OOP": {
                "mse": 14.3,
                "ese": 25.1,
                "lab": 10.5,
                "proj": 10.9
            },
            "DBMS": {
                "mse": 13.8,
                "ese": 24.2,
                "lab": 10.1,
                "proj": 10.5
            },
            "DM": {
                "mse": 14.7,
                "ese": 25.5,
                "lab": 10.7,
                "proj": 11.1
            },
            "CTC": {
                "mse": 13.9,
                "ese": 24.7,
                "lab": 10.3,
                "proj": 10.8
            },
            "RAD": {
                "mse": 14.6,
                "ese": 25.6,
                "lab": 10.7,
                "proj": 11.1
            }
        }
    },
    {
        "prn": "1251070828",
        "roll_no": "520",
        "name": "Rhea Deshmukh",
        "division": "CS_E",
        "batch": "E2",
        "email": "rhea.1251070828@acadpulse.edu",
        "attendance": 91.0,
        "marks": {
            "DS": {
                "mse": 21.8,
                "ese": 37.6,
                "lab": 15.8,
                "proj": 16.3
            },
            "LDM": {
                "mse": 21.8,
                "ese": 37.6,
                "lab": 15.8,
                "proj": 16.3
            },
            "OOP": {
                "mse": 21.5,
                "ese": 37.3,
                "lab": 15.7,
                "proj": 16.2
            },
            "DBMS": {
                "mse": 22.6,
                "ese": 38.6,
                "lab": 16.2,
                "proj": 16.7
            },
            "DM": {
                "mse": 21.8,
                "ese": 37.6,
                "lab": 15.8,
                "proj": 16.3
            },
            "CTC": {
                "mse": 22.9,
                "ese": 39.5,
                "lab": 16.6,
                "proj": 17.1
            },
            "RAD": {
                "mse": 22.2,
                "ese": 38.4,
                "lab": 16.1,
                "proj": 16.6
            }
        }
    }
]


def init_sample_data(file_path):
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(STUDENTS_DATA, f, indent=2)
    print(f"Sample data initialized at {file_path}")


if __name__ == "__main__":
    init_sample_data(os.path.join(os.path.dirname(__file__), "..", "data", "students.json"))
