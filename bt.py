#1. Write python program:
#a) Convert two lists into a dictionary
from itertools import count

if __name__ == '__main__':
    key=[1,2,3,4]
    value=['main','hello','win','life']
    t=dict(zip(key,value))
    print("Dictionary is",t)

#b) Merge two Python dictionaries into one
if __name__ == '__main__':
    dict1={
        'vietnam':'hanoi',
        'thailan':'bangkok',
        'china':'banjiang'
           }
    dict2={
        'vietnam':'hcm',
        'america':'new york'
    }
    dict1.update(dict2)
    print("new dict:",dict1)

'''c) Print the value of key ‘history’ from the below dict
   {‘id’:4, ’history’:’sample’, ’price’:73}'''
if __name__ == '__main__':
    s={
        'id':4,
        'history':'sample',
        'price':73
    }
    print(s['history'])

#d) Initialize dictionary with default values
if __name__ == '__main__':
    s=['a','b','c','d','e']
    my_dict={num: 2 for num in s}
    print("New dict is:",my_dict)

#e) Create a dictionary by extracting the keys from a given dictionary
if __name__ == '__main__':
    s={
        'name':'Linda',
        'age':20,
        'country':'america',
        'job':'teacher',
        'hobby':'music'
    }
    new={key: None for key in s}
    print("New:",new)

#f) Delete a list of keys from a dictionary
if __name__ == '__main__':
    dict={
        'a':1,
        'b':4,
        'd':7,
        'h':12
    }
    print("We have a dict:",dict)
    list_of_keys_want_delete=['a','d','c']
    for key in list_of_keys_want_delete:
        dict.pop(key, None)
    print("Dict:",dict)

#g) Check if a value exists in a dictionary
if __name__ == '__main__':
    dict={
        'a':1,
        'b':6,
        'h':55,
        'k':90,
        'o':75
    }
    value_want_to_check= 11
    if value_want_to_check in dict.values():
        print("This value exist in dict")
    else:
        print("This none exist")

#h) Rename key of a dictionary
if __name__ == '__main__':
    s={
        'ha noi':'pho',
        'vung tau':'hai san',
        'thanh hoa':'nem',
        'binh phuoc':'hat dieu'
    }
    s['hcm']=s.pop('ha noi')
    print("We have new dict:",s)

'''i) Get the key of a minimum value from the following dictionary
      {‘a’:4, ’b’:18, ’c’:73}'''
if __name__ == '__main__':
    s={'a':4, 'b':18, 'c':73}
    minimum_value= min(s, key=s.get)
    print("Key have minimun value is:",minimum_value)

#j) Change value of a key in a nested dictionary
if __name__ == '__main__':
    org = {
        "Marketing": {
            "ID234": "Jane Smith"
        },
        "Sales": {
            "ID123": "Bob Johnson",
            "ID122": "David Lee"
        },
        "Engineering": {
            "ID303": "Radhika Potlapally",
            "ID321": "Maryam Samimi"
        }
    }
    org["Sales"]["ID123"]="Oliver"
    print("new:",org)

#2. Write a Python program that counts the number of times character appear in a text paragraph.
if __name__ == '__main__':
    s=('In Python, there is a very powerful tuple assignment feature that assigns the right-hand side of values into the left-hand side.'
'In another way, it is called unpacking of a tuple of values into a variable.'
'In packing, we put values into a new tuple while in unpacking we extract those values into a single variable.')
    starts={}
    s.lower()
    pos=0
    for ch in s:
        dem=1
        if starts.get(ch) is not None:
            item={'count':dem,'position':[pos]}
            starts[ch]=item
        else:
            dem=int(starts[ch]['count'])+1
            poss=list(starts[ch]['position'])
            poss.append(pos)
            starts[ch]={'count': dem, 'position':poss}
        pos+=1
    keys=sorted(starts.keys())
    for key in keys:
        print(f"Character {key} appearance {starts[key]['count']} time, at{starts[key]['positon']}")

#3. Write a program using a dictionary containing keys starting from 1 and values containing prime numbers less than a value N.
def is_prime(num):
        if num <= 1:
            return False
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                return False
        return True
def primes_less_than_n(n):
        primes_dict = {}
        prime_count = 1
        prime_list = []
        for i in range(2, n):
            if is_prime(i):
                prime_list.append(i)
        for prime in prime_list:
            primes_dict[prime_count] = prime
            prime_count += 1
        return primes_dict
