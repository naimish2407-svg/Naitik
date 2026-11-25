#Secret massgeging Game
def secret_massage():
    import random
    import string
    
    
    #import os
    st = input("Enter a Massage: ")
    words = st.split(" ")
    coding = input("Enter option Coding(1) Decoding(0): ")
    coding = True if (coding == "1") else False
    if(coding):
        newords = []
        for word in words:
            if (len(word) >= 3):
                r1 = random.choice(string.ascii_lowercase)
                r2 = random.choice(string.octdigits)
                stnew = r1 + word[1:] + word[0] + r2
                newords.append(stnew)
            else:
                newords.append(word[::-1])
        print(" ".join(newords))
    else:
        newords = []
        for word in words:
            if (len(word)>=3):
                stnew = word[1:-1]
                stnew = stnew[-1] + stnew[:-1]
                newords.append(stnew)
            else:
                newords.append(word[::-1])
                if __name__ == "__main__":
                    secret_massage()

        print(" ".join(newords))
secret_massage()
#os.makedirs("secret agent".py)
