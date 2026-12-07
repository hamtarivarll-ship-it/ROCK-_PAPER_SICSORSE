import random
class Game:
    USER_SCORE=0
    COMPUTER_SCORE=0
    def __init__(self):
        self.lst=[(1,"rock"),(2,"paper"),(3,"scissors")]
    
    def game(self):
        valid_choices = ["rock", "paper", "scissors"]

        Computer_choose=random.choice(self.lst)
        Userـchoose=input("you can choose the Rock , Paper ,Scissors").strip().lower()
        while Userـchoose not in valid_choices:
                Userـchoose=input("you can choose the Rock , Paper ,Scissors").strip().lower()
            
        if Computer_choose[1]=="rock" and Userـchoose=="scissors":
             self.COMPUTER_SCORE+=1
             print("Computer wins this round!")

        elif Computer_choose[1]=="scissors" and Userـchoose=="rock":
             self.USER_SCORE+=1   
             print("ّUser wins this round!")

        elif Computer_choose[1]=="scissors" and Userـchoose=="paper":
             self.COMPUTER_SCORE+=1   
             print("Computer wins this round!")

        elif Computer_choose[1]=="paper" and Userـchoose=="scissors":
             self.USER_SCORE+=1
             print("ّUser wins this round!")

        elif Computer_choose[1]=="paper" and Userـchoose=="rock":
             self.COMPUTER_SCORE+=1
             print("Computer wins this round!")
             
        elif Computer_choose[1]=="rock" and Userـchoose=="paper":
             self.USER_SCORE+=1
             print("ّUser wins this round!")

        else:
                print("you are Equal!!")
               
        return self.USER_SCORE,self.COMPUTER_SCORE
    def play(self):
        while True:
            self.game()
            if self.USER_SCORE>self.COMPUTER_SCORE:
                  print("User Score:", self.USER_SCORE)
                  print("Computer Score:", self.COMPUTER_SCORE)
                  print("user win")
            elif self.USER_SCORE<self.COMPUTER_SCORE:
                  print("computer win!")   
                  print("User Score:", self.USER_SCORE)
                  print("Computer Score:", self.COMPUTER_SCORE)
            else:
                  print("you are equal!!")
                  print("User Score:", self.USER_SCORE)
                  print("Computer Score:", self.COMPUTER_SCORE)

            user_ask=input("do you like play a game? ").strip().lower()
            if user_ask != "yes":
                break

rock_game=Game()
rock_game.play()
                  
            
        
        