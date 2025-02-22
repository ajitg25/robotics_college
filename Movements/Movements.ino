void setup() 
{
  pinMode(1,OUTPUT);      //pins 1 and 2 are for LF motor
  pinMode(2,OUTPUT);
  pinMode(3,OUTPUT);      //pins 4 and 3 are for RF other
  pinMode(4,OUTPUT);
  pinMode(5,OUTPUT);      //pins 6 and 5 are for LB motor
  pinMode(6,OUTPUT);
  pinMode(7,OUTPUT);      //pins 8 and 7 are for RB other
  pinMode(8,OUTPUT);
  Serial.begin(9600);
}
void forward()
{
  digitalWrite(1,HIGH);
  digitalWrite(2,LOW);
  digitalWrite(3,HIGH);
  digitalWrite(4,LOW);
  
  digitalWrite(5,HIGH);
  digitalWrite(6,LOW);
  digitalWrite(7,HIGH);
  digitalWrite(8,LOW);
}
void left()
{
  digitalWrite(1,LOW);
  digitalWrite(2,HIGH);
  digitalWrite(3,HIGH);
  digitalWrite(4,LOW);
  digitalWrite(5,LOW);
  digitalWrite(6,HIGH);
  digitalWrite(7,HIGH);
  digitalWrite(8,LOW);
}
void right()
{
  digitalWrite(1,HIGH);
  digitalWrite(2,LOW);
  digitalWrite(3,LOW);
  digitalWrite(4,HIGH);
  digitalWrite(5,HIGH);
  digitalWrite(6,LOW);
  digitalWrite(7,LOW);
  digitalWrite(8,HIGH);
}
void backward()
{
  digitalWrite(1,LOW);
  digitalWrite(2,HIGH);
  digitalWrite(3,LOW);
  digitalWrite(4,HIGH);
  digitalWrite(5,LOW);
  digitalWrite(6,HIGH);
  digitalWrite(7,LOW);
  digitalWrite(8,HIGH);
}
void stops()
{
  digitalWrite(1,LOW);
  digitalWrite(2,LOW);
  digitalWrite(3,LOW);
  digitalWrite(4,LOW);
  digitalWrite(5,LOW);
  digitalWrite(6,LOW);
  digitalWrite(7,LOW);
  digitalWrite(8,LOW);
}
void loop(){
  char cmd = ;
  
  switch (cmd) {
  case 'F':
    Serial.println("Forward");
    forward();
    break;
  case 'B':
    Serial.println("Backward");
    backward();
    break;
  case 'L':
    Serial.println("Left");
    left();
    break;
  case 'R':
    Serial.println("right");
    right();
    break;
  
}
