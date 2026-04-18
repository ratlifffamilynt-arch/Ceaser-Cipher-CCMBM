LoCaseAlphebet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z'] 

UpCaseAlphebet = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'] 


whichOne = int(input("""Hi, this is you Ceaser Cipher Maker and Breaker Machine (CCMBM). If you want to make a Ceaser Cipher, type "1". If you want to break a Ceaser Cipher and you have the key type "2". If you want to break a Ceaser Cipher and you don't have the key type "3". Press enter."""))












if whichOne == 1:
    
    OriginalCifer = input('Type in what you want to cipher and press enter. ->')

    key = int(input('What key do you want to use? ->'))

    length = len(OriginalCifer)

    Cifer = list(OriginalCifer)



    for num in range(0, length):
        if Cifer[num] in LoCaseAlphebet:
            old_index = LoCaseAlphebet.index(Cifer[num])
            new_index = (old_index + key) % 26
            Cifer[num] = LoCaseAlphebet[new_index]
        
        elif Cifer[num] in UpCaseAlphebet:
            old_index = UpCaseAlphebet.index(Cifer[num])
            new_index = (old_index + key) % 26
            Cifer[num] = UpCaseAlphebet[new_index]

    CiferAns = Cifer[0]

    for num in range(1, length):
        CiferAns = CiferAns + Cifer[num]
        
    print(CiferAns)








































if whichOne == 2:

    OriginalCifer = input('Type your cipher and press enter. ->')

    key = int(input("What is the key? ->"))

    length = len(OriginalCifer)

    Cifer = list(OriginalCifer)



    for num in range(0, length):
        if Cifer[num] in LoCaseAlphebet:
            old_index = LoCaseAlphebet.index(Cifer[num])
            new_index = old_index - key
            Cifer[num] = LoCaseAlphebet[new_index]
            
        elif Cifer[num] in UpCaseAlphebet:
            old_index = UpCaseAlphebet.index(Cifer[num])
            new_index = old_index - key
            Cifer[num] = UpCaseAlphebet[new_index]




    CiferAns = Cifer[0]

    for num in range(1, length):
        CiferAns = CiferAns + Cifer[num]
    
    print(CiferAns)






























if whichOne == 3:


    OriginalCipher = input('Type your cipher and press enter and I will tell you all the possible out comes that your cipher   could be you can find the real one. ->')
  
    length = len(OriginalCipher)
  
  
  
    for key in range(0, 26):
  
        cipher = list(OriginalCipher)
  
  
        for num in range(0, length):
            if cipher[num] in LoCaseAlphebet:
                old_index = LoCaseAlphebet.index(cipher[num])
                new_index = old_index - key
                cipher[num] = LoCaseAlphebet[new_index]
              
            elif cipher[num] in UpCaseAlphebet:
                old_index = UpCaseAlphebet.index(cipher[num])
                new_index = old_index - key
                cipher[num] = UpCaseAlphebet[new_index]
  
  
  
  
        cipherAns = cipher[0]
  
        for num in range(1, length):
            cipherAns = cipherAns + cipher[num]
  
        print(cipherAns)
  
  
  
