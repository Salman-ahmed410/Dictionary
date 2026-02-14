student_data = {'id1':

{'name': ['Sara'],

'class': ['11'],

'subject_integration': ['business, accounting , economy']

},

'id2':

{'name': ['David'],

'class': ['10'],

'subject_integration': ['computer science, computer engineering, computer programming']

},

'id3':

{'name': ['Sara'],

'class': ['11'],

'subject_integration': ['business, accounting , economy']

},

'id4':

{'name': ['Surya'],

'class': ['12'],

'subject_integration': ['bioglogy,physics,chemistry']

},

}

result = {}

for key,value in student_data.items():
    if value not in result.values():
        result[key] = value

print(result)       