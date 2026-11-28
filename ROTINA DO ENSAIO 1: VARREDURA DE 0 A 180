#include <Servo.h>
const int servoPin1 = 9;   // Servo 1 na porta 9
const int servoPin2 = 10;  // Servo 2 na porta 10
Servo servo1;
Servo servo2;
int tempoDelay = 1000;     // 1000 ms = 1 segundo
 
void setup() {
  Serial.begin(9600);
  servo1.attach(servoPin1);
  servo2.attach(servoPin2);
  Serial.println("Programa iniciado para dois servos.");
  Serial.println("Servo 1 (porta 9) | Servo 2 (porta 10)");
  servo1.write(90);        // Servo 1 fixo em 90 graus
  servo2.write(0);         // Servo 2 comeca em 0 graus
  delay(tempoDelay);
  // Movimento do Servo 2: de 0 a 180 graus em passos de 10
  for (int angulo = 0; angulo <= 180; angulo += 10) {
    servo1.write(90);      // mantem fixo em 90
    servo2.write(angulo);  // movimenta de 0 a 180
    Serial.print("Servo 1: ");
    Serial.print(90);
    Serial.print(" | Servo 2: ");
    Serial.println(angulo);
    delay(tempoDelay);
  }
  servo1.detach();         // desliga os servos ao final
  servo2.detach();
  Serial.println("Movimento concluido.");
}
 
void loop() {
  // Nada a executar
}
