

# 
# bill=int(input("enter your electricity bill in units"))
# if bill<=100:
#   print(bill*2,"you have to pay")
# elif bill>100 and bill<=200:
#   cost=100*2
#   bills=bill-100
#   cost=cost+bills*3
#   print(cost,)
# elif bill>200 and bill<=300:
#   cost=bill-200
#   bills=cost*5
#   cost=bills+500
#   print(cost,)
# elif bill>300:
#   cost=bill-300
#   bills=1000+cost*7
#   print(bills,)

# num=int(input("Enter a number"))
# for i in range(1,11):
#   print(num,"X",i,"=",num*i)

# num=3
# fact=1
# for i in range(1,num+1):
#   fact=fact*i
# print(fact,)

# 
# num=123
# rev=0
# while num>0:
#   digit=num%10
#   rev=rev*10+digit
#   num=num//10
# print(rev,)

# num=10
# count=0
# for i in range(2,num+1):
#   if num%i==0:
#     count+=1
# if count==1:
#   print(num,"it is a prime number")
# else:
#   print(num,"it is not aprime number")

# num=10
# a=0
# b=1
# for i in range(1,11):
#   c=a+b  
#   print(a,)
#   a=b
#   b=c

# num=12321
# number=num
# palindrome=0
# while num>0:
#   digit=num%10
#   palindrome=palindrome*10+digit
#   num=num//10
# if number==palindrome:
#   print(palindrome, "is palindrome")
# else:
#   print("not a palindrome")

# num=[10,20,35,30,40]
# greatest=num[0]
# for i in range(len(num)):
#   if num[i]>greatest:
#     greatest=num[i]
# print(greatest)


# game={
#   "secret_number":7,
#   "attempts":0,
#   "max_attempts":5,
# }
# while game["attempts"]<game["max_attempts"]:
#   num=int(input("enter a number"))
#   game["attempts"]+=1
#   if num==game["secret_number"]:
#     print("congratulations you won the gift")
#   elif num>game["secret_number"]:
#     print("you are high")
#   elif num<game["secret_number"]:
#     print("you are low")
# else:
#   print("you are acceded more than attempts ")

# num=[200,100,1,4,9,10,20,32,56,76,23,54,1]
# max=0
# for i in range(len(num)):
#   for j in range(len(num)):
#     if num[j]>max:
#       max=num[j]
#       break
# print(max,)


# a=[1,2,3]
# for i in range(len(a)):
#   for j in range(len(a)):
#     if a[i]!=a[j]:
#       print(a[i],  a[j],)

# print all combination of two numbers from 1 to 5
# num=[1,2,3,4,5]
# for i in range(len(num)):
#   for j in range(len(num)):
#     if num[i]!=num[j]:
#       print(num[i],num[j],)

# print the multiplation tables from 1 to 10

# num=[1,2,3,4,5,6,7,8,9,10]
# for i in range(len(num)):
#   for j in range(len(num)):
#     print(num[i],"x" ,num[j], "=",num[i]*num[j],)

# find all pairs in a list whose sum is 10
# num=[2,4,3,5,7,8]
# for i in range(len(num)):
#   for j in range(i+1,len(num)):
#     if num[i]+num[j]==10:
        # print(num[i],num[j],)   
       
      
# count number of occurences of each number in a list
      

# num=[10,20,30,40,50,40,30,20,20,10]
# occurs={}
# for i in range(len(num)):
#     if num[i] not in occurs:
#       occurs[num[i]]=0
#     for j in range(1,len(num)):
#       if num[i]==num[j]:
#         occurs[num[j]]+=1
# print(occurs,)

# find the duplicate numbers in a list

# num=[10,20,30,40,50,70,10,30,70]
# frequency={}
# for i in range(len(num)):
#   if num[i] not in frequency:
#     frequency[num[i]]=0
#   for j in range(i+1,len(num)):
#     if num[i]==num[j]:
#       frequency[num[i]]+=1
#       if frequency[num[i]]==1:
#         print(num[i],)

# find the common elements between the lists

# num=[10,20,30,40,50]
# num1=[30,40,50,60,70]
# frequency={}
# for i in range(len(num)):
#   if num[i] not in frequency:
#     frequency[num[i]]=0
#   for j in range(len(num1)):
#     if num[i]==num1[j]:
#       frequency[num[i]]+=1
#       if frequency[num[i]]==1:
#         print(num[i],)

# find all pairs whose difference is 5

# num=[10,20,30,40,50]
# num1=[15,13,10,5,35]
# for i in range(len(num)):
#   for j in range(len(num1)):
#     if num1[i]-num[j]==abs(5):
#       print(num1[i],num[j],)

# for num in range(2,101):
#   count=0
#   for i in range(2,num+1):
#     if num%i==0:
#       count+=1
#   if count>1:
#     print(num, "not a prime")
#   elif count==1:
#     print(num,"is prime number")

# num=[10,20,30,25,35,40,50]
# num1=[12,15,60,90,93,100]
# for i in range(len(num)):
#   if num[i]%3==0 and num[i]%5==0:
#     print(num[i],)
# for j in range(len(num1)):
#   if num1[j]%3==0 and num1[j]%5==0:
#     print(num1[j],)
# num=[10,20,15,12,12,13,17,11,4,10,50,13,60]
# target=25

# for i in range(len(num)):
#   for j in range(i+1,len(num)):
#     if num[i]+num[j]==target:
#       if num[i] not in num[:i]:
#         print(num[i],)

# num1=[100,20,25,30,40,50,60,70,75,80,90]
# max=num1[0]
# for i in range(len(num1)):
#   for j in range(len(num1)):
#     if num1[j]>max:
#       max=num1[j]
# print(max,)

# num1=[100,20,25,30,40,50,60,70,75,80,90]
# max=num1[0]
# second_largest=0
# for i in range(len(num1)):
#   for j in range(len(num1)):
#     if num1[j]>max:
#       max=num1[j]
#     if num1[j]>second_largest and num1[j]<max:
#       second_largest=num1[j]
# print(second_largest,)

# list=[90,70,10,50,40,100,20]
# for i in range(len(list)):
#   for j in range(i+1,len(list)):
#     if list[j]>list[i]:
#       temp=list[i]
#       list[i]=list[j]
#       list[j]=temp
      
# print(list,)


for num in range(1,1000):
  temp=num
  total=0
  power=len(str(temp))
  while temp>0:
    digit=temp%10
    total=total+digit**power
    temp=temp//10
  if total==num:
    print(total,)
   
  
        


      
    
        






    



  
  
 

