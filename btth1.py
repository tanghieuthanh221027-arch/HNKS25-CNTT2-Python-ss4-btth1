total_bill = int(input('Enter the total invoice amount : '))
if total_bill > 500000 :
    discount = total_bill * 0.1
else :
    discount = total_bill

print(f'''--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---
Số tiền được giảm giá : {discount}
Tổng tiền kháck phải trả : {total_bill - discount}
''')
