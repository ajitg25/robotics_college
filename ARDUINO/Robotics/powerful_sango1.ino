// C++ code
//

/* concept was to make a sensor for cars ,
so the temp sensor measures the temp of engine
if it is more than 200 the LED will glow or if
the bumper of car is less than a dist of 20 unit
then the buzzer and LED will be ON. */
const int tmp = A0;
void setup()
{
  Serial.begin(9600);
  pinMode(13, OUTPUT);
  
  pinMode(A5,INPUT);
  pinMode(A4, OUTPUT);
  pinMode(9, OUTPUT);
}

void loop()
{
  int Temp = analogRead(tmp);
  Serial.print("Temp:");
  Serial.println(Temp);
  

  digitalWrite(A4,HIGH);
 
  digitalWrite(A4, LOW);
  float time_taken = pulseIn(A5, HIGH);
  float dist = time_taken * 0.5 *343/100000;
  Serial.print("Dist:");
  Serial.println(dist);
  
  if (dist<20){
    Serial.println("DANGER");
    tone(9,100);
    delay(1000);
    digitalWrite(9,HIGH); 
    
  }  
  else{
    noTone(9); 
  	digitalWrite(9,LOW); 
  }
  if ((Temp>200) || (dist<20)){    //47 celsius in sensor==201
  	digitalWrite(13,HIGH);
  }
  else{
    digitalWrite(13,LOW);
  }
}