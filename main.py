import random
import time

# ANSI Color Codes
GREEN = '\033[92m'
RED = '\033[91m'
BLUE = '\033[94m'
YELLOW = '\033[93m'
MAGENTA = '\033[95m'
CYAN = '\033[96m'
RESET = '\033[0m'

class penaltygame:
    directions = ["TL", "TR", "BL", "BR", "C"]
    def intro(self):
        print(f"{MAGENTA}{'='*60}")
        print(f"{'='*15} Welcome to the Penalty Shootout Game! {'='*13}")
        print(f"{'='*60}{RESET}")
        print(f"{BLUE}In this game, you will select a team and compete against the computer in a penalty shootout.")
        print(f"You will choose the direction to shoot and the direction to dive as a goalkeeper.")
        print(f"The team with the most goals after 5 rounds wins. If it's a tie, it goes into sudden death!{RESET}")
        print(f"{GREEN}Good luck and have fun playing!{RESET}\n")

    def select_team_type(self):
        print(f"{CYAN}Select the type of teams you want to play with:{RESET}")
        print(f"{BLUE}1. International Teams")
        print(f"2. Club Teams{RESET}")
        choice = input(f"{YELLOW}Enter your choice (1 or 2): {RESET}")
        while choice not in ["1", "2"]:
            print(f"{RED}Invalid choice. Please enter 1 or 2.{RESET}")
            choice = input(f"{YELLOW}Enter your choice (1 or 2): {RESET}")
        self.choice = choice

    def select_team(self):
        # Define team lists
        computer_team_list_international = ["Portugal","Argentina","Spain","Germany","France","Netherlands","Italy","England","Brazil","Uruguay","Belgium","Croatia","Denmark","Switzerland","Sweden","Mexico","Colombia"]
        computer_team_list_club = ["Real Madrid","Barcelona","Manchester United","Liverpool","Bayern Munich","Juventus","Paris Saint-Germain","Chelsea","Manchester City","AC Milan","Inter Milan","Arsenal","Tottenham Hotspur","Ajax","Porto","Benfica","Athletico Madrid","Borussia Dortmund","RB Leipzig","AS Roma","Napoli","Lazio"]

        if self.choice == "1":
            usernameinput = input("Enter your international team name: ")
            self.user_team = usernameinput.capitalize()
            self.computer_team = random.choice(computer_team_list_international)

        else:  # self.choice == "2"
            usernameinput = input("Enter your club team name: ")
            self.user_team = usernameinput.capitalize()
            self.computer_team = random.choice(computer_team_list_club)

        while self.computer_team == self.user_team:
            if self.choice == "1":
                self.computer_team = random.choice(computer_team_list_international)
            else:
                self.computer_team = random.choice(computer_team_list_club)
        print(f"{GREEN}You have selected {self.user_team} and the computer has selected {self.computer_team}.{RESET}")

    def cointoss(self):
        time.sleep(1)
        print(f"{CYAN}Time for the coin toss. Choose between heads or tails !{RESET}")
        time.sleep(1)
        cointoss_choice= ["HEADS","TAILS"]
        user_choice = input(f"{YELLOW}Enter your choice (Heads/Tails): {RESET}")
        while user_choice.upper() not in cointoss_choice:
            print(f"{RED}Invalid Input. Choose between Heads or Tails: {RESET}")
            user_choice = input(f"{YELLOW}Enter your choice (Heads/Tails): {RESET}")
        cointoss_result = random.choice(cointoss_choice)
        time.sleep(1)
        print(f"{MAGENTA}Flipping the coin...{RESET}")
        time.sleep(3)
        print(f"{CYAN}The coin toss result is: {cointoss_result}{RESET}")
        if user_choice.upper() == cointoss_result.upper():
            print(f"{GREEN}Congratulations! You won the coin toss. You will go first.{RESET}")
            self.user_first = True
        else:
            print(f"{RED}Sorry! You lost the coin toss. {self.computer_team} will go first.{RESET}")
            self.user_first = False

    def penalty_shootout(self):
        self.user_score = 0
        self.computer_score = 0
        self.user_kicks_taken = 0
        self.computer_kicks_taken = 0
        early_win = False
        for i in range(1,6):
            print(f"{MAGENTA}Round {i}:{RESET}")
            if self.user_first:
                self.user_shoot()
                print(f"{CYAN}Current Score: {self.user_team} {self.user_score} - {self.computer_score} {self.computer_team}{RESET}")
                early_win = self.check_early_win()
                if early_win:
                    break
                self.computer_shoot()
                print(f"{CYAN}Current Score: {self.user_team} {self.user_score} - {self.computer_score} {self.computer_team}{RESET}")
                early_win = self.check_early_win()
                if early_win:
                    break
            else:
                self.computer_shoot()
                print(f"{CYAN}Current Score: {self.user_team} {self.user_score} - {self.computer_score} {self.computer_team}{RESET}")
                early_win = self.check_early_win()
                if early_win:
                    break
                self.user_shoot()
                print(f"{CYAN}Current Score: {self.user_team} {self.user_score} - {self.computer_score} {self.computer_team}{RESET}")
                early_win = self.check_early_win()
                if early_win:
                    break
            
            time.sleep(2)
        
        if not early_win:
            if self.user_score > self.computer_score:
                print(f"{GREEN}Congratulations! {self.user_team} wins the penalty shootout!{RESET}")
            elif self.user_score < self.computer_score:
                print(f"{RED}Sorry! {self.computer_team} wins the penalty shootout!{RESET}")
            else:
                print(f"{YELLOW}It's a tie! The shootout will go into sudden death!{RESET}")
                self.sudden_death()
        
    def user_shoot(self):

        computer_save = random.choice(self.directions)
        user_direction = input(f"{YELLOW}Choose what direction you want to shoot {self.directions}: {RESET}")
        while (user_direction.upper()) not in self.directions:
            print(f"{RED}Invalid Choice. Choose a valid direction ! {RESET}")
            user_direction = input(f"{YELLOW}Choose what direction you want to shoot {self.directions}: {RESET}")
        print(f"{BLUE}Your shot direction: {user_direction.upper()}, Goalkeeper's dive direction: {computer_save}{RESET}")
        time.sleep(1)

        if (user_direction.upper() == computer_save):
            print(f"{RED}The {self.computer_team} goalkeeper saved the shot !{RESET}")
        else:
            print(f"{GREEN}You scored with that fantastic shot!{RESET}")
            self.user_score += 1
        self.user_kicks_taken += 1
        
    def computer_shoot(self):
        computer_shot_direction = random.choice(self.directions)
        user_save = input(f"{YELLOW}Choose what direction you want to dive {self.directions}: {RESET}")
        while(user_save.upper() not in self.directions):
            print(f"{RED}Invalid choice. Choose a valid direction !{RESET}")
            user_save = input(f"{YELLOW}Choose what direction you want to dive {self.directions}: {RESET}")
       
        
        print(f"{BLUE}Your dive direction: {user_save.upper()}, opponent's shot direction: {computer_shot_direction}{RESET}")
        time.sleep(1)
        
        if (user_save.upper() == computer_shot_direction):
            print(f"{GREEN}You saved the shot!{RESET}")
        else:
            print(f"{RED}The opponent shot the ball into your net!{RESET}")
            self.computer_score += 1
        self.computer_kicks_taken += 1
    
    def sudden_death(self):
        while self.user_score == self.computer_score:
            print(f"{MAGENTA}Sudden Death Round:{RESET}")
            if self.user_first:
                self.user_shoot()
                self.computer_shoot()
            else:
                self.computer_shoot()
                self.user_shoot()
            print(f"{CYAN}Current Score: {self.user_team} {self.user_score} - {self.computer_score} {self.computer_team}{RESET}")
            time.sleep(2)
        if self.user_score > self.computer_score:
            print(f"{GREEN}Congratulations, You won! {self.user_team} wins the penalty shootout!{RESET}")
        else:
            print(f"{RED}Sorry You lost! {self.computer_team} wins the penalty shootout!{RESET}")

    def check_early_win(self):
        user_remaining = 5 - self.user_kicks_taken
        computer_remaining = 5 - self.computer_kicks_taken
        if self.user_score > self.computer_score + computer_remaining:
            print(f"{GREEN}Congratulations,! {self.user_team} wins the penalty shootout!{RESET}")
            return True
        elif self.computer_score > self.user_score + user_remaining:
            print(f"{RED}Sorry! {self.computer_team} wins the penalty shootout!{RESET}")
            return True
        return False

    def play_again(self):
        """
        Asks the player if they want to play another match.
        Returns True if they want to continue, False if they want to exit.
        """
        print(f"{MAGENTA}\n" + "="*50 + f"{RESET}")
        response = input(f"{CYAN}Do you want to play again? (yes/no): {RESET}").lower()
        while response not in ["yes", "no", "y", "n"]:
            print(f"{RED}Invalid input. Please enter 'yes' or 'no'.{RESET}")
            response = input(f"{CYAN}Do you want to play again? (yes/no): {RESET}").lower()
        
        if response in ["yes", "y"]:
            print(f"{MAGENTA}\n" + "="*50 + f"{RESET}")
            print(f"{GREEN}Starting a new match...\n{RESET}")
            return True
        else:
            print(f"{GREEN}\nThanks for playing! Goodbye!{RESET}")
            print(f"{MAGENTA}" + "="*50 + f"{RESET}")
            return False

    def start(self):
        """
        Main game loop - keeps running matches until user chooses to exit.
        Each iteration plays one complete penalty shootout match.
        """
        play = True
        match_count = 0
        
        while play:
            match_count += 1
            print(f"{MAGENTA}\n{'*'*50}")
            print(f"MATCH #{match_count}")
            print(f"{'*'*50}\n{RESET}")
            
            self.select_team_type()
            self.select_team()
            self.cointoss()
            self.penalty_shootout()
            
            play = self.play_again()


# MAIN PROGRAM EXECUTION

if __name__ == "__main__":
    game = penaltygame()
    game.intro()
    game.start()
