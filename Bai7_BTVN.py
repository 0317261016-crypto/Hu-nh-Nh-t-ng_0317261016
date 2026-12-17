
# 1. Khai báo Dictionary
portfolio = {"FPT": 2000, "MWG": 3500, "HPG": 10000}

market_prices = {"FPT": 135000, "MWG": 52000, "HPG": 28500}

# 2. Tính tổng giá trị danh mục
total_value = 0

for stock in portfolio:
    value = portfolio[stock] * market_prices[stock]
    total_value += value

print("Tổng giá trị danh mục:", total_value, "VNĐ")

# 3. Tìm mã cổ phiếu có giá trị lớn nhất
max_value = 0
max_stock = ""

for stock in portfolio:
    value = portfolio[stock] * market_prices[stock]

    if value > max_value:
        max_value = value
        max_stock = stock

print("Mã cổ phiếu có giá trị lớn nhất:", max_stock)
print("Giá trị tương ứng:", max_value, "VNĐ")
