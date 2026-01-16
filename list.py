num = [1,2,3,4,5,4,3,2,1]

Start = 0
end = len(num)-1
 
while Start<=end:
    if (num[Start] != num[end]):
        print("Not Palindrome List")
        break
    Start += 1
    end -= 1
else:
    print("Palindrome List")
