USERS = {
    "admin01": {
        "username": "admin01",
        "password": "123456",
        "role": "admin",
        "is_active": True,
    },
    "student01": {
        "username": "student01",
        "password": "123456",
        "role": "user",
        "is_active": True,
    },
    "student02": {
        "username": "student02",
        "password": "123456",
        "role": "user",
        "is_active": False,
    },
}

RESOURCES = {
    1: {
        "id": 1,
        "title": "JWT Authorization",
        "description": "Tài liệu hướng dẫn giải mã JWT",
        "url": "https://example.com/jwt.pdf",
        "is_published": True,
        "created_by": "admin01",
    },
    2: {
        "id": 2,
        "title": "Internal Exam Guide",
        "description": "Tài liệu nội bộ chưa công khai",
        "url": "https://example.com/internal.pdf",
        "is_published": False,
        "created_by": "admin01",
    },
}