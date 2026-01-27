#include <iostream>
#include <cstdlib>
#include <ctime>
using namespace std;

void rockPaperScissors() {
  string playerChoice;
  string computerChoice;
  cout << "Choose Rock, Paper or Scissors: ";
  cin >> playerChoice;
  //Don't worry about this, it will help us with random
  srand(time(NULL));
  
  int computerNum = rand() % 4;
  
  if (computerNum == 1) {
      computerChoice = "Rock";
  }
  
  else if (computerNum == 2) {
      computerChoice = "Paper";
  }
  
  else if (computerNum == 3) {
      computerChoice = "Scissors";
  }
  
  


  cout << "You chose " << playerChoice << endl;
  cout << "The computer chose " << computerChoice <<endl;
  //You can uncomment the line above once you get the computer choice variable working

//Below here, you should create the code to check who wins, just like we did before
 if (playerChoice == "Rock") {
    
    if (computerChoice == "Rock") {
        cout << "Tie";
    }

    else if (computerChoice == "Paper") {
        cout << "Lose";
    }

    else if (computerChoice == "Scissors"){
        cout << "Win";
    }
 } 

else if (playerChoice == "Paper") {
    if (computerChoice == "Rock") {
        cout << "Win";
    }

    else if (computerChoice == "Paper") {
        cout << "Tie";
    }

    else if (computerChoice == "Scissors") {
        cout << "Lose";
    }
}

else if (playerChoice == "Scissors") {
    if (computerChoice == "Rock") {
        cout << "Lose";
    }

    else if (computerChoice == "Paper") {
        cout << "Win";
    }

    else if (computerChoice == "Scissors") {
        cout << "Tie";
    }
}
  


}
//End your rockPaperScissors function before this point
int main() {
  rockPaperScissors();
  return 0;
}