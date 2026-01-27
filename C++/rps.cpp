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
      computerChoice == "Rock";
  }
  
  else if (computerNum == 2) {
      computerChoice == "Paper";
  }
  
  else if (computerNum == 3) {
      computerChoice == "Scissors";
  }
  
  


  cout << "You chose " << playerChoice << endl;
  cout << "The computer chose " << computerChoice <<endl;
  //You can uncomment the line above once you get the computer choice variable working

//Below here, you should create the code to check who wins, just like we did before
// if (playerChoice == "rock" && 


  


}
//End your rockPaperScissors function before this point
int main() {
  rockPaperScissors();
  return 0;
}