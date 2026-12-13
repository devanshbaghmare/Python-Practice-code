class demo:
    school = "ABC college"

    @classmethod
    def class_method(cls):
        return cls.school

result = demo.class_method()
print(result)