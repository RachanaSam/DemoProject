student = {}

student ={'Name':'Rachana','age':30,'Name':'Rani'}
print(student)
print(student.get('Name'))
print(student['Name'])
print(student.keys())
print(student.values())
print(student.items())
student['age']=20
student['Location']='Ireland'#add new key : value pair
student.update({'age':25})
student.pop('age')
student.popitem()#remove last item
student.setdefault('pin','A91p2')
#Nexted Dictionary
students = {'s1':{'Name':"Rachana",'Age':10,"Location":"Ireland"},'s2':{'Name':"Rani",'Age':20,"Location":"India"},'s3':{'Name':"Anna",'Age':30,"Location":"Kerala"},'Contact':[2,3,4]}
print(students['s2']['Location'])
print(students['Contact'][2])