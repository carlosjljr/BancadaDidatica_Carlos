#include <Servo.h>
const int servo1Pin = 9;
const int servo2Pin = 10;
Servo servo1;
Servo servo2;
int tempoDelay = 1000;     // 1000 ms = 1 segundo
int positions[] = {0, 45, 90, 135, 180};  // posicoes de cada servo
 
void setup() {
  Serial.begin(9600);
  servo1.attach(servo1Pin);
  servo2.attach(servo2Pin);
  Serial.println("Programa iniciado.");
  Serial.println("Servo 1 | Servo 2");
  // Laco duplo para gerar todas as combinacoes
  for (int i = 0; i < 5; i++) {       // Servo 1
    for (int j = 0; j < 5; j++) {     // Servo 2
      servo1.write(positions[i]);
      servo2.write(positions[j]);
      Serial.print("S1: ");
      Serial.print(positions[i]);
      Serial.print(" | S2: ");
      Serial.println(positions[j]);
      delay(tempoDelay);
    }
  }
  servo1.detach();         // desliga os servos ao final
  servo2.detach();
  Serial.println("Movimento concluido - 25 combinacoes executadas.");
}
 
void loop() {
  // Nada a executar
}
