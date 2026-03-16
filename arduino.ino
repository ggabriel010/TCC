int ky035 = A0; // Pino analógico do sensor Hall

unsigned long ultimoTempo = 0;
const int intervalo = 10; // 10 ms = 100 amostras/segundo

// Função de suavização (Média de 10 leituras)
int lerSensorSuave(int pino) {
  long soma = 0;
  const int n = 10;
  for (int i = 0; i < n; i++) {
    soma += analogRead(pino);
    delayMicroseconds(200); // Pequeno intervalo para estabilizar o ADC
  }
  return soma / n;
}

void setup() {
  Serial.begin(9600); // Inicia comunicação serial
}

void loop() {
  // Controle de tempo sem usar delay() (Multitarefa cooperativa)
  if (millis() - ultimoTempo >= intervalo) {
    ultimoTempo = millis();

    // 1. Leitura e Filtragem
    int sinalKy035 = lerSensorSuave(ky035);

    // 2. Envio de dados para gráfico (Serial Plotter / Python)
    float tempo = millis() / 1000.0; // Converte para segundos
    
    Serial.print(tempo);
    Serial.print(",");
    Serial.println(sinalKy035);
  }
}