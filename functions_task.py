##qn1
items = ['sql', '123', 'python']

result = list(filter(lambda x: x.isalpha(), items))
print(result)

##qn2
products = [
    {'id': 1, 'name': 'laptop', 'category': 'electronics', 'price': 1200, 'instock': True},
    {'id': 2, 'name': 'smartphone', 'category': 'electronics', 'price': 800, 'instock': False}
]

instock_products = list(filter(lambda p: p['instock'], products))
print(instock_products)

##qn3
course = [
    {'title': 'Ancient Civilizations', 'genre': 'history'},
    {'title': 'Corporate Finance', 'genre': 'commerce'},
    {'title': 'Modern World History', 'genre': 'history'}
]

history_courses = list(filter(lambda c: c['genre'] == 'history', course))
print(history_courses)

#qn4
emails = [
    'ram.sharma@gmail.com',
    'spam@hooya.com',
    'virus@malware.net',
    'shyam.kumar@workcorp.com'
]

blacklist = ('@hooya.com', '@malware.net')

spam_emails = list(filter(lambda e: e.endswith(blacklist), emails))
print(spam_emails)

##qn5
price = [100, 50, 200, 75]

discounted_price = list(map(lambda p: p * 0.8, price))
print(discounted_price)

#qn6
def skip_two(lst):
    return [lst[i] for i in range(1, min(len(lst), 12), 3)]

print(skip_two([0,1,2,3,4,5,6,7,8,9,10,11,12,13]))

##qn7
def remove_at_idx(lst, idx):
    if idx < 0 or idx >= len(lst):
        return lst
    return lst[:idx] + lst[idx+1:]

print(remove_at_idx([10, 20, 30, 40], 2))

##qn8
text = input("Enter a string: ")

cleaned = ''.join(char if char.isalnum() else '#' for char in text)
print("Cleaned string:", cleaned)

##qn9
users_db = {}

def register_user(username, password, email):
    if username in users_db:
        return "Username already exists"
    users_db[username] = {'password': password, 'email': email}
    return f"Registration successful for {username}"

def login_user(username, password):
    if username not in users_db:
        return "User not found"
    if users_db[username]['password'] != password:
        return "Incorrect password"
    return f"Welcome back, {username}"

# Testing
print(register_user('ram', 'ram123', 'ram@email.com'))
print(register_user('shyam', 'shyam456', 'shyam@email.com'))
print(register_user('hari', 'hari231', 'hari@email.com'))

print(login_user('ram', 'ram123'))

##qn10
inventory = [{'name': 'Laptop', 'price': 50000, 'quantity': 5}]

def add_product(name, price, quantity):
    for p in inventory:
        if p['name'].lower() == name.lower():
            print("Product already exists")
            return
    if price > 0 and quantity > 0:
        inventory.append({'name': name, 'price': price, 'quantity': quantity})
        print("Product added successfully")

def view_products():
    print("Name\tPrice\tQuantity")
    for p in inventory:
        print(f"{p['name']}\t{p['price']}\t{p['quantity']}")

def total_value():
    total = sum(p['price'] * p['quantity'] for p in inventory)
    print("Total Inventory Value:", total)

##qn11
contacts = [{'name': 'Ram kc', 'phone': '9801234567', 'email': 'ram@email.com'}]

def is_valid_phone(phone):
    return phone.isdigit() and len(phone) == 10

def is_valid_email(email):
    return '@' in email and '.' in email

def add_contact(name, phone, email):
    for c in contacts:
        if c['name'].lower() == name.lower():
            print("Duplicate contact")
            return
    if is_valid_phone(phone) and is_valid_email(email):
        contacts.append({'name': name, 'phone': phone, 'email': email})
        print("Contact added successfully")

def display_contacts():
    for c in contacts:
        print(c)

def search_contact(name):
    for c in contacts:
        if c['name'].lower() == name.lower():
            print(c)
            return
    print("Contact not found")