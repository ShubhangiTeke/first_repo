
def cal_rect_area(l,b):
    return l*b

def cal_rect_peri(l,b):
    return 2*(l+b)

if __name__== "__main__":
    print(f"running module : {__name__}")
    l=10
    b=20
    area = cal_rect_area(l,b)
    print("area : ",area)