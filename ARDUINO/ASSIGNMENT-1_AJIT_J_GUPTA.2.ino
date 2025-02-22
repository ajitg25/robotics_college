// C++ code
//
int buttonState = 0;
int i=0;
void setup()
{
  pinMode(2, OUTPUT);
  pinMode(3, OUTPUT);
  pinMode(4, OUTPUT);
  pinMode(5, OUTPUT);
  pinMode(6, OUTPUT);
  pinMode(7, OUTPUT);
  pinMode(8, OUTPUT);
  pinMode(9, OUTPUT);
  pinMode(10, OUTPUT);
  pinMode(11, OUTPUT);
  pinMode(12, OUTPUT);
  pinMode(13, OUTPUT);
  pinMode(14, OUTPUT);
  pinMode(15, OUTPUT);
  pinMode(16, OUTPUT);
 
  
}

void loop()
{	
  

  buttonState = digitalRead(17);
  while(buttonState==HIGH){
    if (i==0){
    	digitalWrite(2,HIGH);
    	digitalWrite(3,HIGH);
    	digitalWrite(4,HIGH);
    	digitalWrite(5,HIGH);
    	digitalWrite(7,HIGH);
    	digitalWrite(8,HIGH);
    	digitalWrite(10,HIGH);
    	digitalWrite(11,HIGH);
    	digitalWrite(13,HIGH);
    	digitalWrite(14,HIGH);
      	digitalWrite(15,HIGH);
      	digitalWrite(16,HIGH);
  		delay(1000);
      	digitalWrite(2,LOW);
    	digitalWrite(3,LOW);
    	digitalWrite(4,LOW);
    	digitalWrite(5,LOW);
    	digitalWrite(7,LOW);
    	digitalWrite(8,LOW);
    	digitalWrite(10,LOW);
    	digitalWrite(11,LOW);
    	digitalWrite(13,LOW);
    	digitalWrite(14,LOW);
      	digitalWrite(15,LOW);
      	digitalWrite(16,LOW);
  		delay(1000);
    }
    else if(i==1){
      	digitalWrite(5,HIGH);
    	digitalWrite(3,HIGH);
    	digitalWrite(14,HIGH);
    	digitalWrite(6,HIGH);
    	digitalWrite(16,HIGH);
    	digitalWrite(9,HIGH);
    	digitalWrite(12,HIGH);
      	digitalWrite(15,HIGH);
  		delay(1000);
      	digitalWrite(5,LOW);
    	digitalWrite(3,LOW);
    	digitalWrite(14,LOW);
    	digitalWrite(6,LOW);
    	digitalWrite(16,LOW);
    	digitalWrite(9,LOW);
    	digitalWrite(12,LOW);
      	digitalWrite(15,LOW);
  		delay(1000);
    }
    else if(i==2){
      	
    	digitalWrite(2,HIGH);
    	digitalWrite(4,HIGH);
    	digitalWrite(3,HIGH);
    	digitalWrite(7,HIGH);
    	digitalWrite(16,HIGH);
    	digitalWrite(10,HIGH);
    	digitalWrite(8,HIGH);
      	digitalWrite(9,HIGH);
    	digitalWrite(11,HIGH);
      	digitalWrite(14,HIGH);
      	digitalWrite(15,HIGH);
  		delay(1000);
      	digitalWrite(2,LOW);
    	digitalWrite(4,LOW);
    	digitalWrite(3,LOW);
    	digitalWrite(7,LOW);
    	digitalWrite(16,LOW);
    	digitalWrite(10,LOW);
    	digitalWrite(8,LOW);
      	digitalWrite(9,LOW);
    	digitalWrite(11,LOW);
      	digitalWrite(14,LOW);
      	digitalWrite(15,LOW);
  		delay(1000);
    }
    else if(i==3){
      	digitalWrite(2,HIGH);
    	digitalWrite(4,HIGH);
    	digitalWrite(3,HIGH);
    	digitalWrite(7,HIGH);
    	digitalWrite(16,HIGH);
    	digitalWrite(10,HIGH);
    	digitalWrite(8,HIGH);
      	digitalWrite(9,HIGH);
     
    	digitalWrite(13,HIGH);
      	digitalWrite(14,HIGH);
      	digitalWrite(15,HIGH);
  		delay(1000);
      	digitalWrite(2,LOW);
    	digitalWrite(4,LOW);
    	digitalWrite(3,LOW);
    	digitalWrite(7,LOW);
    	digitalWrite(16,LOW);
    	digitalWrite(10,LOW);
    	digitalWrite(8,LOW);
      	digitalWrite(9,LOW);
      	
    	digitalWrite(13,LOW);
      	digitalWrite(14,LOW);
      	digitalWrite(15,LOW);
  		delay(1000);
    }
    else if(i==4){
      	
    	digitalWrite(3,HIGH);
    	digitalWrite(4,HIGH);
    	digitalWrite(5,HIGH);
    	digitalWrite(7,HIGH);
    	digitalWrite(8,HIGH);
    	digitalWrite(10,HIGH);
    	digitalWrite(9,HIGH);
    	digitalWrite(13,HIGH);
      	digitalWrite(16,HIGH);
  		delay(1000);
      	
    	digitalWrite(3,LOW);
    	digitalWrite(4,LOW);
    	digitalWrite(5,LOW);
    	digitalWrite(7,LOW);
    	digitalWrite(8,LOW);
    	digitalWrite(10,LOW);
    	digitalWrite(13,LOW);
    	digitalWrite(9,LOW);
      	digitalWrite(16,LOW);
  		delay(1000);
    }
    
  
    else if(i==5){
      	
    	digitalWrite(2,HIGH);
    	digitalWrite(4,HIGH);
    	digitalWrite(3,HIGH);
    	digitalWrite(5,HIGH);
    	digitalWrite(16,HIGH);
    	digitalWrite(10,HIGH);
    	digitalWrite(8,HIGH);
      	digitalWrite(9,HIGH);
    	digitalWrite(13,HIGH);
      	digitalWrite(14,HIGH);
      	digitalWrite(15,HIGH);
  		delay(1000);
      	digitalWrite(2,LOW);
    	digitalWrite(4,LOW);
    	digitalWrite(3,LOW);
    	digitalWrite(5,LOW);
    	digitalWrite(16,LOW);
    	digitalWrite(10,LOW);
    	digitalWrite(8,LOW);
      	digitalWrite(9,LOW);
    	digitalWrite(13,LOW);
      	digitalWrite(14,LOW);
      	digitalWrite(15,LOW);
  		delay(1000);
    }
    else if(i==6){
      	
    	digitalWrite(2,HIGH);
    	digitalWrite(3,HIGH);
    	digitalWrite(4,HIGH);
    	digitalWrite(5,HIGH);
    	digitalWrite(9,HIGH);
    	digitalWrite(8,HIGH);
    	digitalWrite(10,HIGH);
    	digitalWrite(11,HIGH);
    	digitalWrite(13,HIGH);
    	digitalWrite(14,HIGH);
      	digitalWrite(15,HIGH);
      	digitalWrite(16,HIGH);
  		delay(1000);
      	digitalWrite(2,LOW);
    	digitalWrite(3,LOW);
    	digitalWrite(4,LOW);
    	digitalWrite(5,LOW);
    	digitalWrite(9,LOW);
    	digitalWrite(8,LOW);
    	digitalWrite(10,LOW);
    	digitalWrite(11,LOW);
    	digitalWrite(13,LOW);
    	digitalWrite(14,LOW);
      	digitalWrite(15,LOW);
      	digitalWrite(16,LOW);
  		delay(1000);
    }
    else if(i==7){
      	
    	digitalWrite(2,HIGH);
    	digitalWrite(3,HIGH);
    	digitalWrite(10,HIGH);
    	digitalWrite(6,HIGH);
    	digitalWrite(8,HIGH);
    	digitalWrite(9,HIGH);
    	digitalWrite(12,HIGH);
      	digitalWrite(15,HIGH);
  		delay(1000);
      	digitalWrite(2,LOW);
    	digitalWrite(3,LOW);
    	digitalWrite(10,LOW);
    	digitalWrite(6,LOW);
    	digitalWrite(8,LOW);
    	digitalWrite(9,LOW);
    	digitalWrite(12,LOW);
      	digitalWrite(15,LOW);
  		delay(1000);
    }
    else if(i==8){
      	digitalWrite(2,HIGH);
    	digitalWrite(3,HIGH);
    	digitalWrite(4,HIGH);
    	digitalWrite(5,HIGH);
    	digitalWrite(7,HIGH);
    	digitalWrite(8,HIGH);
    	digitalWrite(10,HIGH);
    	digitalWrite(11,HIGH);
    	digitalWrite(13,HIGH);
    	digitalWrite(14,HIGH);
      	digitalWrite(15,HIGH);
      	digitalWrite(16,HIGH);
      	digitalWrite(9,HIGH);
  		delay(1000);
      	digitalWrite(2,LOW);
    	digitalWrite(3,LOW);
    	digitalWrite(4,LOW);
    	digitalWrite(5,LOW);
    	digitalWrite(7,LOW);
    	digitalWrite(8,LOW);
    	digitalWrite(10,LOW);
    	digitalWrite(11,LOW);
    	digitalWrite(13,LOW);
    	digitalWrite(14,LOW);
      	digitalWrite(15,LOW);
      	digitalWrite(16,LOW);
        digitalWrite(9,LOW);

  		delay(1000);
    }
    else if(i==9){
      	digitalWrite(2,HIGH);
    	digitalWrite(3,HIGH);
    	digitalWrite(4,HIGH);
    	digitalWrite(5,HIGH);
    	digitalWrite(7,HIGH);
    	digitalWrite(8,HIGH);
    	digitalWrite(10,HIGH);
    	digitalWrite(9,HIGH);
    	digitalWrite(13,HIGH);
      	digitalWrite(16,HIGH);
  		delay(1000);
      	digitalWrite(2,LOW);
    	digitalWrite(3,LOW);
    	digitalWrite(4,LOW);
    	digitalWrite(5,LOW);
    	digitalWrite(7,LOW);
    	digitalWrite(8,LOW);
    	digitalWrite(10,LOW);
    	digitalWrite(13,LOW);
    	digitalWrite(9,LOW);
      	digitalWrite(16,LOW);
  		delay(1000);
    }
    if (i==9){
      	i=0;
    }
    else{  
    	i++;
    }
    
  }
}

  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  