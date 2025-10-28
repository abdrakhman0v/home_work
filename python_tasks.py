#1

def filter_and_sorted_users(users):
    names_list = []
    adults = []
    for user in users:
        age = user.get('age')
        if age > 18:
            adults.append(user)

    users_sorted = sorted(adults, key=lambda user: user['age'])
    for user in users_sorted:
        if user in adults:
            names_list.append(user['name'])

    return names_list
   


users = [
    {"name": "Али", "age": 20},
    {"name": "Тима", "age": 17},
    {"name": "Сыймык", "age": 25}
]

# print(filter_and_sorted_users(users))

# 2

def merge_product_data(prices, stock):
    merged = {}

    for p in prices:
        merged[p['id']] = p

    for s in stock:
        if s['id'] in merged:
            merged[s['id']].update(s)
        else:
            merged[s['id']] = s

    products = list(merged.values())
    return products


prices = [{"id": 1, "price": 100}, {"id": 2, "price": 200}]
stock = [{"id": 1, "quantity": 5}, {"id": 3, "quantity": 10}]

# print(merge_product_data(prices, stock))

# 3
from collections import Counter
def count_unique_values(data):
    count = Counter(data)
    return count

list_ = [2,2,34,'banana', 'banana', True, False, False, 2]
# print(count_unique_values(list_))


# 4 
def students_average(grades):
    keys = []
    values = []
    for key in grades.keys():
        keys.append(key)
    for grade in grades.values():
        average_grade = sum(grade) / len(grade)
        values.append(average_grade)
    grades = dict(zip(keys, values))
    key = None
    for k, v in grades.items():
        if v == max(values):
            key = k
            return key
    
grades = {"Али": [100, 90, 80], "Тима": [90, 90, 95], "Иска": [70, 85, 100]}
# print(students_average(grades))

# 5
def common_keys(dict1, dict2):
    # result = set()
    # keys = set()
    # keys1 = dict1.keys()
    # keys2 = dict2.keys()
    # for k in keys1:
    #     keys.add(k)
    # for k in keys2:
    #     if k in keys:
    #         result.add(k)
    # return result
    return set(dict1.keys() & dict2.keys())

    
dict1 = {2:4, 4:4, 3:5}
dict2 = {2:5, 3:2}

# print(common_keys(dict1, dict2))

# 6
def sum_dict_values(dict1, dict2):
    result = dict1
    for k, v in dict2.items():
        result[k] = result.get(k, 0) + v
    return result

d1 = {'a': 5, 'b': 3}
d2 = {'a': 2, 'c': 7}
# print(sum_dict_values(d1, d2))

# 7
def unique_words(sentence):
    lowered = sentence.lower()
    replaced = lowered.replace('.', '').replace(',', '').replace(':', '')
    splitted = replaced.split(' ')
    return set(splitted)

sentence = "Привет. Меня зовут Темирлан. Мне 19 лет."
# print(unique_words(sentence))

# 8
def squares_dict(n):
    result = {}
    result[n] = n**2
    return result

# print(squares_dict(4))

# 9
def is_anagram(word1, word2):
    if sorted(word1) == sorted(word2):
        return True
    else:
        return False    
    
# print(is_anagram('hello', 'olleh'))

# 10
def product_stats(products):
    result = {}
    for p in products:
        category = p['category']
        price = p['price']

        if category not in result:
            result[category] = []
        result[category].append(price)

    for category in result:
        result[category] = sum(result[category]) / len(result[category])
    
    return result

products = [
    {"name": "Хлеб", "category": "Еда", "price": 30},
    {"name": "Молоко", "category": "Еда", "price": 60},
    {"name": "Мыло", "category": "Быт", "price": 40}
]

print(product_stats(products))








