/*
  PI_IV_MedirNeblina_V6.1 - Monitor Inteligente de Neblina com ESP32-CAM e HTU21D
  Desenvolvido para projeto de conclusão de curso - Sistema de detecção de névoa em tempo real
  Versão 6.1 - Consolidação final do código em arquivo único
  
  Funcionalidades principais:
  - Captura e análise de imagens em tempo real
  - Detecção de névoa baseada em contraste e bordas
  - Medições de temperatura, umidade e ponto de orvalho
  - Análise de risco de condensação e neblina
  - Calibração simples com dois pontos (0% e 100%)
  - Interface web responsiva
  - Armazenamento em SD card com logs organizados
  - Sistema de estabilização para medições consistentes
  
  ==================== HISTÓRICO DE VERSÕES ====================

  V6.1 - 29/10/2025 - Consolidação Final e Unificação do Código
    • Unificação de todo o código em arquivo único para facilitar deploy
    • Organização modular interna com seções bem definidas
    • Remoção de dependências desnecessárias
    • Código otimizado para compilação rápida

  V6.0 - 25/10/2025 - Otimização de Performance e Memória
    • Tasks FreeRTOS com prioridades adequadas
    • Cache de respostas JSON para servidor web
    • Buffers de tamanho fixo para melhor controle de memória
    • Delay não-bloqueantes para operações críticas

  V5.9 - 20/10/2025 - Resolução de Conflitos I2C/SPI
    • Implementação de mutex para acesso I2C
    • Sequenciamento rigoroso de inicialização (SD → Câmera → Sensor)
    • Reset periódico do barramento I2C
    • Intervalos de leitura não conflitantes

  V5.8 - 18/10/2025 - Análise Visual e Estabilização Avançada
    • Sistema de imagens processadas para verificação visual
    • Estabilização melhorada com detecção de mudanças bruscas
    • Interface de calibração com valores de referência
    • Log de sistema com registro de inicializações

  V5.7 - 15/10/2025 - Sistema Estável e Robusto
    • Operação contínua 24/7 sem intervenção
    • Tasks paralelas para máximo desempenho
    • Navegador de arquivos integrado
    • Interface web moderna e responsiva

  V5.0 - 10/10/2025 - Preparação para Produção
    • Watchdogs desativados para operação contínua
    • Proteção contra brownout
    • Sistema de recuperação automática
    • Logs detalhados de eventos do sistema

  V4.2 - 08/10/2025 - Resolução de Watchdog
    • Controle granular do watchdog (disableCore0WDT/disableCore1WDT)
    • Operações seguras de SD card
    • Reinicialização seletiva de periféricos

  V4.0 - 05/10/2025 - Interface Profissional
    • Design web responsivo com abas
    • Gráficos e visualizações em tempo real
    • Controles intuitivos e status visual
    • Experiência do usuário aprimorada

  V3.0 - 02/10/2025 - Arquitetura de Tasks
    • Implementação de FreeRTOS para multitarefa
    • Mutex para controle de concorrência
    • Tasks dedicadas para servidor web e processamento
    • Performance significativamente melhorada

  V2.2 - 28/09/2025 - Formato Universal de Dados
    • Migração de .XLS para .TXT (CSV)
    • Botão único para controle do LED
    • Salvamento robusto de 3 imagens
    • Cabeçalho automático em arquivos

  V2.1 - 25/09/2025 - Análise Visual Completa
    • Salvamento de 3 imagens processadas
    • Imagens de bordas e contraste para validação
    • Planilha única com histórico cumulativo
    • Verificação visual dos cálculos

  V2.0 - 22/09/2025 - Base Sólida e Modular
    • Refatoração completa do código
    • Arquitetura modular e organizada
    • Sistema de calibração persistente
    • Documentação extensiva

  V1.2 - 18/09/2025 - Código Limpo e Comentado
    • Padronização de nomenclaturas
    • Comentários detalhados em todas as funções
    • Mensagens de log organizadas
    • Código de fácil manutenção

  V1.1 - 15/09/2025 - Correções de Estabilidade
    • Sistema de recuperação da câmera
    • Proteção contra falhas de captura
    • Mensagens de debug aprimoradas
    • Estabilização do servidor web

  V1.0 - 12/09/2025 - Refinamentos Gerais
    • Normalização de métricas aprimorada
    • Limites robustos para calibração
    • Classificação textual ajustada
    • Handlers HTTP otimizados

  V0.9 - 08/09/2025 - Sistema de Calibração
    • Calibração interativa via web e serial
    • Persistência de dados no SD card
    • Interface de calibração na webpage
    • Dois pontos de referência (0% e 100%)

  V0.7 - 05/09/2025 - Infraestrutura Completa
    • Implementação do cartão SD (SD_MMC)
    • Salvamento de imagens JPEG e dados CSV
    • Configuração NTP para timestamps
    • Estrutura de arquivos organizada

  V0.5 - 02/09/2025 - Interface Web
    • Página HTML com snapshot ao vivo
    • Controle de LED via web
    • Exibição de métricas em tempo real
    • Endpoints JSON para integração

  V0.2 - 30/08/2025 - Algoritmo de Detecção
    • Implementação do operador Sobel para bordas
    • Cálculo de desvio padrão para contraste
    • Score combinado (contraste + bordas)
    • Sistema de classificação textual

  V0.1 - 28/08/2025 - Métricas Básicas
    • Captura em GRAYSCALE QQVGA
    • Cálculo de brilho médio
    • Estrutura inicial de processamento
    • Primeiras métricas de imagem

  V0.0 - 25/08/2025 - Início do Projeto
    • Configuração básica da câmera ESP32-CAM
    • Captura JPEG e servidor web simples
    • Estrutura inicial do projeto
    • Primeiros testes de hardware

  ==================== CARACTERÍSTICAS PRINCIPAIS ====================

  • Código unificado em arquivo único para fácil implantação
  • Detecção de neblina por análise de contraste e bordas
  • Interface web responsiva com visualização em tempo real
  • Sistema de calibração persistente com dois pontos
  • Salvamento automático de dados e imagens no SD card
  • Tasks paralelas para processamento e servidor web
  • Estabilização avançada de medições
  • Recuperação automática de falhas
  • Logs detalhados e timestamp preciso

  ==================== ESTRUTURA DO CÓDIGO UNIFICADO ====================

  SEÇÃO 1: Configurações e Definições
  SEÇÃO 2: Variáveis Globais e Estruturas
  SEÇÃO 3: Protótipos de Funções
  SEÇÃO 4: Sistema de Inicialização
  SEÇÃO 5: Processamento de Imagem
  SEÇÃO 6: Sensor HTU21D
  SEÇÃO 7: Sistema de Calibração
  SEÇÃO 8: Estabilização de Dados
  SEÇÃO 9: Gerenciamento de Arquivos SD
  SEÇÃO 10: Servidor Web e Interface
  SEÇÃO 11: Tasks FreeRTOS
  SEÇÃO 12: Funções de Utilitárias

  ==================== CONFIGURAÇÕES ====================

  Hardware:
    - ESP32-CAM AI-Thinker
    - Sensor HTU21D (Temperatura/Umidade)
    - Cartão SD (formato FAT32)
    - Fonte 5V 2A
    - Conexão WiFi 2.4GHz

  Pinos:
    - Flash LED: GPIO4
    - HTU21D SDA: GPIO13
    - HTU21D SCL: GPIO12
    - SD Card: Slot dedicado
    - Câmera: Configuração padrão AI-Thinker

  Rede:
    - SSID: [Configurar no código]
    - Senha: [Configurar no código]
    - IP automático ou modo AP

  ==================== USO ====================

  1. Conectar ao WiFi ou access point
  2. Acessar IP no navegador
  3. Calibrar sistema nos pontos 0% e 100% neblina
  4. Monitorar em tempo real pela interface web
  5. Dados salvos automaticamente no SD card

  ==================== ESTRUTURA DE ARQUIVOS ====================

  SD Card:
    /log_neblina.csv      - Dados das medições
    /calibracao.txt       - Configurações de calibração
    /system_log.txt       - Log de eventos do sistema
    /images/              - Imagem salva (original)

  ===================================================================
*/

#include "esp_camera.h"
#include "WiFi.h"
#include "WebServer.h"
#include "FS.h"
#include "SD_MMC.h"
#include <soc/soc.h>
#include <soc/rtc_cntl_reg.h>
#include "esp_task_wdt.h"
#include "time.h"
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "freertos/semphr.h"
#include <Wire.h>
#include <math.h>

// =============================================
// CONFIGURAÇÕES DO SISTEMA - VERSÃO 6.1
// =============================================

// Arquivos de armazenamento no SD Card
#define LOG_FILENAME "/log_neblina.csv"
#define CALIBRATION_FILENAME "/calibracao.txt"
#define SYSTEM_LOG_FILENAME "/system_log.txt"

// Configurações de rede WiFi - ajuste conforme seu ambiente
const char* WIFI_SSID = "Net_177casa2";
const char* WIFI_PASS = "anasophia0304";

// Pinagem do sensor HTU21D
#define SDA_PIN 13      // Pino SDA para HTU21D
#define SCL_PIN 12      // Pino SCL para HTU21D
#define HTU21D_ADDRESS 0x40

// Comandos do HTU21D
#define HTU21D_CMD_TEMP_HOLD 0xE3
#define HTU21D_CMD_HUM_HOLD 0xE5
#define HTU21D_CMD_TEMP_NO_HOLD 0xF3
#define HTU21D_CMD_HUM_NO_HOLD 0xF5
#define HTU21D_CMD_WRITE_USER_REG 0xE6
#define HTU21D_CMD_READ_USER_REG 0xE7
#define HTU21D_CMD_SOFT_RESET 0xFE

// Intervalos de operação otimizados para melhor performance
const int SAVE_INTERVAL_MS = 30000;        // Salvar a cada 30 segundos
const int MEASUREMENT_INTERVAL_MS = 3000;  // Medir a cada 3 segundos
const int IMAGE_UPDATE_INTERVAL_MS = 4000; // Atualizar imagem web a cada 4 segundos
const int SENSOR_READ_INTERVAL_MS = 5000;  // Ler sensor a cada 5 segundos

// Sistema de estabilização - suaviza as medições
const int MOVING_AVERAGE_SIZE = 10;  // Tamanho da média móvel
const int STABILITY_THRESHOLD = 5;   // Limite para considerar estável

// =============================================
// CONFIGURAÇÃO DOS PINOS DA CÂMERA ESP32-CAM
// =============================================
#define PWDN_GPIO_NUM     32
#define RESET_GPIO_NUM    -1
#define XCLK_GPIO_NUM      0
#define SIOD_GPIO_NUM     26
#define SIOC_GPIO_NUM     27
#define Y9_GPIO_NUM       35
#define Y8_GPIO_NUM       34
#define Y7_GPIO_NUM       39
#define Y6_GPIO_NUM       36
#define Y5_GPIO_NUM       21
#define Y4_GPIO_NUM       19
#define Y3_GPIO_NUM       18
#define Y2_GPIO_NUM        5
#define VSYNC_GPIO_NUM    25
#define HREF_GPIO_NUM     23
#define PCLK_GPIO_NUM     22

// Servidor web na porta 80
WebServer server(80);

// =============================================
// VARIÁVEIS GLOBAIS DO SISTEMA
// =============================================

// Estados do sistema
volatile bool cameraReady = false;           // Status da câmera
volatile bool sdCardAvailable = false;       // Status do SD card
volatile bool flashState = false;            // Estado do flash (LIGADO/DESLIGADO)
volatile bool autoAdjustEnabled = false;     // Modo de ajuste automático da câmera
volatile bool systemInitialized = false;     // Sistema totalmente inicializado
volatile bool sensorReady = false;           // Status do sensor HTU21D
String systemStartTime = "";                 // Timestamp de inicialização

// =============================================
// SISTEMA DE CALIBRAÇÃO - VALORES INICIAIS
// =============================================

// Valores de referência para calibração
// Estes valores são ajustados quando o usuário calibra o sistema
float stdDevClear = 75.0;    // Desvio padrão para cena SEM neblina (0%)
float stdDevFog   = 35.0;    // Desvio padrão para cena COM neblina (100%)
float edgeClear   = 0.65;    // Densidade de bordas para cena SEM neblina
float edgeFog     = 0.25;    // Densidade de bordas para cena COM neblina

// Estados da calibração
bool clearCalibrated = false;  // Ponto SEM neblina foi calibrado?
bool fogCalibrated = false;    // Ponto COM neblina foi calibrado?
bool isCalibrated = false;     // Sistema totalmente calibrado?

// =============================================
// MEDIÇÕES ATUAIS DO SISTEMA
// =============================================

// Valores medidos em tempo real
float currentStdDev = 50.0;          // Desvio padrão atual (contraste)
float currentEdgeDensity = 0.30;     // Densidade de bordas atual
float fogLevel = 50.0;               // Nível de neblina calculado (0-100%)

// Status descritivos para interface
String currentFogStatus = "Não Calibrado";
String currentVisibility = "Indeterminada";

// =============================================
// SENSOR HTU21D - VARIÁVEIS AMBIENTAIS
// =============================================

float currentTemperature = 0.0;      // Temperatura atual em °C
float currentHumidity = 0.0;         // Umidade relativa atual em %
float currentDewPoint = 0.0;         // Ponto de orvalho calculado em °C
float tempDewDifference = 0.0;       // Diferença entre temperatura e ponto de orvalho
String condensationRisk = "✅ Normal"; // Status de risco de condensação

// Histórico para média móvel do sensor
float tempHistory[MOVING_AVERAGE_SIZE];
float humHistory[MOVING_AVERAGE_SIZE];
int sensorHistoryIndex = 0;

// =============================================
// SISTEMA DE ESTABILIZAÇÃO (MÉDIA MÓVEL)
// =============================================

// Histórico para cálculo de média móvel
float fogLevelHistory[MOVING_AVERAGE_SIZE];
float stdDevHistory[MOVING_AVERAGE_SIZE];
float edgeHistory[MOVING_AVERAGE_SIZE];
int historyIndex = 0;                // Índice atual no histórico
float lastStableFogLevel = 50.0;     // Último valor estável de neblina
int stableCount = 0;                 // Contador de estabilidade

// =============================================
// COMUNICAÇÃO E SINCRONIZAÇÃO
// =============================================

String cachedJsonResponse = "{}";     // Cache da resposta JSON para web
SemaphoreHandle_t cameraMux = NULL;   // Mutex para acesso seguro à câmera
SemaphoreHandle_t i2cMux = NULL;      // Mutex para acesso seguro ao I2C

// =============================================
// IMPLEMENTAÇÃO DAS FUNÇÕES PRINCIPAIS
// =============================================

/**
 * Inicializa a comunicação I2C para o sensor HTU21D
 */
bool initI2C() {
  Wire.begin(SDA_PIN, SCL_PIN);
  Wire.setClock(100000); // 100kHz
  delay(100);
  
  // Tenta comunicar com o sensor
  Wire.beginTransmission(HTU21D_ADDRESS);
  byte error = Wire.endTransmission();
  
  if (error == 0) {
    Serial.println("✅ Sensor HTU21D detectado e inicializado");
    return true;
  } else {
    Serial.printf("❌ Erro na comunicação I2C com HTU21D: %d\n", error);
    return false;
  }
}

/**
 * Reinicializa a comunicação I2C para evitar conflitos
 */
void resetI2C() {
  Wire.end();
  delay(50);
  Wire.begin(SDA_PIN, SCL_PIN);
  Wire.setClock(100000);
  delay(50);
}

/**
 * Realiza soft reset no sensor HTU21D
 */
void resetHTU21D() {
  if (xSemaphoreTake(i2cMux, pdMS_TO_TICKS(1000)) == pdTRUE) {
    Wire.beginTransmission(HTU21D_ADDRESS);
    Wire.write(HTU21D_CMD_SOFT_RESET);
    Wire.endTransmission();
    delay(15); // Tempo de reset
    xSemaphoreGive(i2cMux);
  }
}

/**
 * Lê temperatura do sensor HTU21D
 */
float readTemperature() {
  if (xSemaphoreTake(i2cMux, pdMS_TO_TICKS(1000)) != pdTRUE) {
    return currentTemperature;
  }
  
  unsigned long startTime = millis();
  Wire.beginTransmission(HTU21D_ADDRESS);
  Wire.write(HTU21D_CMD_TEMP_HOLD);
  
  if (Wire.endTransmission() != 0) {
    xSemaphoreGive(i2cMux);
    resetI2C();
    return currentTemperature;
  }
  
  delay(50); // Tempo de conversão
  
  Wire.requestFrom(HTU21D_ADDRESS, 3);
  unsigned long waitStart = millis();
  
  while (Wire.available() < 3) {
    if (millis() - waitStart > 100) {
      xSemaphoreGive(i2cMux);
      resetI2C();
      return currentTemperature;
    }
    delay(1);
  }
  
  unsigned int msb = Wire.read();
  unsigned int lsb = Wire.read();
  unsigned int checksum = Wire.read();
  
  xSemaphoreGive(i2cMux);
  
  unsigned int rawValue = (msb << 8) | lsb;
  rawValue &= 0xFFFC; // Remove os 2 bits de status
  
  float temperature = -46.85 + (175.72 * rawValue / 65536.0);
  
  // Verifica se a leitura é plausível
  if (temperature < -40 || temperature > 125) {
    resetI2C();
    return currentTemperature;
  }
  
  return temperature;
}

/**
 * Lê umidade do sensor HTU21D
 */
float readHumidity() {
  if (xSemaphoreTake(i2cMux, pdMS_TO_TICKS(1000)) != pdTRUE) {
    return currentHumidity;
  }
  
  Wire.beginTransmission(HTU21D_ADDRESS);
  Wire.write(HTU21D_CMD_HUM_HOLD);
  
  if (Wire.endTransmission() != 0) {
    xSemaphoreGive(i2cMux);
    resetI2C();
    return currentHumidity;
  }
  
  delay(16); // Tempo de conversão para umidade
  
  Wire.requestFrom(HTU21D_ADDRESS, 3);
  unsigned long waitStart = millis();
  
  while (Wire.available() < 3) {
    if (millis() - waitStart > 100) {
      xSemaphoreGive(i2cMux);
      resetI2C();
      return currentHumidity;
    }
    delay(1);
  }
  
  unsigned int msb = Wire.read();
  unsigned int lsb = Wire.read();
  unsigned int checksum = Wire.read();
  
  xSemaphoreGive(i2cMux);
  
  unsigned int rawValue = (msb << 8) | lsb;
  rawValue &= 0xFFFC; // Remove os 2 bits de status
  
  float humidity = -6.0 + (125.0 * rawValue / 65536.0);
  
  // Aplica limites de plausibilidade
  if (humidity < 0) humidity = 0;
  if (humidity > 100) humidity = 100;
  
  return humidity;
}

/**
 * Calcula ponto de orvalho usando a fórmula de Magnus
 */
float calculateDewPoint(float temperature, float humidity) {
  if (humidity <= 0) return temperature;
  
  float a = 17.27;
  float b = 237.7;
  
  float alpha = log(humidity / 100.0) + (a * temperature) / (b + temperature);
  float dewPoint = (b * alpha) / (a - alpha);
  
  return dewPoint;
}

/**
 * Determina risco de condensação baseado na diferença temperatura-orvalho
 */
String getCondensationRisk(float temp, float dewPoint) {
  float diff = temp - dewPoint;
  
  if (diff <= 1.0) return "🌫️ Condensação Iminente";
  if (diff <= 2.0) return "💧 Alto Risco de Neblina";
  if (diff <= 3.0) return "⚠️ Risco Moderado";
  if (diff <= 5.0) return "🔶 Baixo Risco";
  return "✅ Condições Normais";
}

/**
 * Aplica média móvel nas leituras do sensor
 */
void applySensorStabilization(float newTemp, float newHum) {
  tempHistory[sensorHistoryIndex] = newTemp;
  humHistory[sensorHistoryIndex] = newHum;
  sensorHistoryIndex = (sensorHistoryIndex + 1) % MOVING_AVERAGE_SIZE;
  
  float tempSum = 0.0, humSum = 0.0;
  for(int i = 0; i < MOVING_AVERAGE_SIZE; i++) {
    tempSum += tempHistory[i];
    humSum += humHistory[i];
  }
  
  currentTemperature = tempSum / MOVING_AVERAGE_SIZE;
  currentHumidity = humSum / MOVING_AVERAGE_SIZE;
  currentDewPoint = calculateDewPoint(currentTemperature, currentHumidity);
  tempDewDifference = currentTemperature - currentDewPoint;
  condensationRisk = getCondensationRisk(currentTemperature, currentDewPoint);
}

/**
 * Inicializa a câmera ESP32-CAM com configurações otimizadas
 * Retorna true se bem-sucedido, false caso contrário
 */
bool initCamera() {
  camera_config_t config;
  
  // Configuração dos pinos da câmera
  config.ledc_channel = LEDC_CHANNEL_0;
  config.ledc_timer = LEDC_TIMER_0;
  config.pin_d0 = Y2_GPIO_NUM;
  config.pin_d1 = Y3_GPIO_NUM;
  config.pin_d2 = Y4_GPIO_NUM;
  config.pin_d3 = Y5_GPIO_NUM;
  config.pin_d4 = Y6_GPIO_NUM;
  config.pin_d5 = Y7_GPIO_NUM;
  config.pin_d6 = Y8_GPIO_NUM;
  config.pin_d7 = Y9_GPIO_NUM;
  config.pin_xclk = XCLK_GPIO_NUM;
  config.pin_pclk = PCLK_GPIO_NUM;
  config.pin_vsync = VSYNC_GPIO_NUM;
  config.pin_href = HREF_GPIO_NUM;
  config.pin_sscb_sda = SIOD_GPIO_NUM;
  config.pin_sscb_scl = SIOC_GPIO_NUM;
  config.pin_pwdn = PWDN_GPIO_NUM;
  config.pin_reset = RESET_GPIO_NUM;
  config.xclk_freq_hz = 20000000;
  config.pixel_format = PIXFORMAT_JPEG;

  // Ajusta qualidade baseado na disponibilidade de PSRAM
  if (psramFound()) {
    config.frame_size = FRAMESIZE_VGA;
    config.jpeg_quality = 8;
    config.fb_count = 2;
    Serial.println("✅ PSRAM detectada - Qualidade alta ativada");
  } else {
    config.frame_size = FRAMESIZE_VGA;
    config.jpeg_quality = 10;
    config.fb_count = 1;
    Serial.println("⚠️  PSRAM não detectada - Qualidade padrão");
  }

  // Tenta inicializar a câmera
  esp_err_t err = esp_camera_init(&config);
  if (err != ESP_OK) {
    Serial.printf("❌ Erro na inicialização da câmera: 0x%x\n", err);
    return false;
  }

  // Aplica configurações iniciais e prepara o flash
  applyCameraSettings(autoAdjustEnabled);
  pinMode(4, OUTPUT);
  digitalWrite(4, LOW);
  cameraReady = true;
  
  Serial.printf("📷 Câmera inicializada com sucesso - Modo: %s\n", 
                autoAdjustEnabled ? "AUTO" : "MANUAL");
  return true;
}

/**
 * Tenta recuperar a câmera em caso de falha
 * Útil quando a câmera para de responder
 */
bool recoverCamera() {
  Serial.println("🔄 Tentando recuperar a câmera...");
  if (xSemaphoreTake(cameraMux, pdMS_TO_TICKS(2000)) == pdTRUE) {
    // Reinicia completamente a câmera
    esp_camera_deinit();
    safeDelayMs(500);
    bool ok = initCamera();
    xSemaphoreGive(cameraMux);
    return ok;
  }
  return false;
}

/**
 * Inicializa o cartão SD e cria estrutura de diretórios
 * Retorna true se o SD card estiver disponível
 */
bool initSDCard() {
  Serial.println("💾 Inicializando cartão SD...");
  
  // Tenta montar o sistema de arquivos SD
  if (!SD_MMC.begin("/sdcard", true)) {
    Serial.println("❌ Falha na montagem do sistema de arquivos SD");
    return false;
  }
  
  // Verifica se há um cartão físico presente
  if (SD_MMC.cardType() == CARD_NONE) {
    Serial.println("❌ Nenhum cartão SD detectado no slot");
    return false;
  }
  
  // Cria diretório para imagens se não existir
  if (!SD_MMC.exists("/images")) {
    SD_MMC.mkdir("/images");
    Serial.println("📁 Diretório /images criado para armazenamento");
  }
  
  // Testa escrita no arquivo de log
  File f = SD_MMC.open(LOG_FILENAME, FILE_APPEND);
  if (f) {
    f.close();
    Serial.println("✅ SD Card inicializado e pronto para uso");
    return true;
  } else {
    Serial.println("❌ Erro ao acessar arquivo de log - verifique o cartão");
    return false;
  }
}

/**
 * Conecta ao WiFi ou cria access point se não conseguir
 */
void setupWiFi() {
  Serial.print("📡 Conectando à rede WiFi ");
  WiFi.begin(WIFI_SSID, WIFI_PASS);
  
  // Aguarda conexão por até 20 segundos
  unsigned long start = millis();
  while (WiFi.status() != WL_CONNECTED && millis() - start < 20000) {
    Serial.print(".");
    delay(500);
  }
  
  // Verifica se conectou com sucesso
  if (WiFi.status() == WL_CONNECTED) {
    Serial.println("\n✅ Conectado com sucesso! IP: " + WiFi.localIP().toString());
    // Configura horário via NTP para timestamps precisos
    configTime(-3 * 3600, 0, "pool.ntp.org", "time.nist.gov");
  } else {
    // Modo Access Point - útil para configuração inicial
    Serial.println("\n🌐 Modo Access Point ativado");
    Serial.println("📶 Conecte-se à rede: ESP32-CAM-Neblina");
    Serial.println("🔑 Senha: 12345678");
    WiFi.softAP("ESP32-CAM-Neblina", "12345678");
    Serial.println("📍 IP do Access Point: " + WiFi.softAPIP().toString());
  }
}

/**
 * Aplica configurações específicas da câmera baseado no modo selecionado
 * Modo AUTO: Câmera ajusta automaticamente exposição e balanço de branco
 * Modo MANUAL: Configurações fixas para calibração consistente
 */
void applyCameraSettings(bool autoAdjust) {
  sensor_t *s = esp_camera_sensor_get();
  
  if (autoAdjust) {
    // MODO AUTOMÁTICO - ideal para uso normal
    s->set_brightness(s, 0);
    s->set_contrast(s, 0);
    s->set_saturation(s, 0);
    s->set_whitebal(s, 1);        // Balanço de branco automático
    s->set_awb_gain(s, 1);
    s->set_wb_mode(s, 0);
    s->set_exposure_ctrl(s, 1);   // Controle de exposição automático
    s->set_aec2(s, 0);
    s->set_ae_level(s, 0);
    s->set_aec_value(s, 300);
    s->set_gain_ctrl(s, 1);       // Controle de ganho automático
    s->set_agc_gain(s, 0);
    s->set_gainceiling(s, (gainceiling_t)6);
    s->set_bpc(s, 0);
    s->set_wpc(s, 0);
    s->set_raw_gma(s, 1);
    s->set_lenc(s, 0);
    s->set_hmirror(s, 0);
    s->set_vflip(s, 0);
    s->set_dcw(s, 1);
    s->set_colorbar(s, 0);
  } else {
    // MODO MANUAL - ideal para calibração
    s->set_brightness(s, 0);
    s->set_contrast(s, 2);        // Contraste ligeiramente aumentado
    s->set_saturation(s, 0);
    s->set_whitebal(s, 0);        // Balanço de branco fixo
    s->set_awb_gain(s, 0);
    s->set_wb_mode(s, 0);
    s->set_exposure_ctrl(s, 0);   // Exposição fixa
    s->set_aec2(s, 0);
    s->set_ae_level(s, 0);
    s->set_aec_value(s, 800);     // Valor de exposição fixo
    s->set_gain_ctrl(s, 0);       // Ganho fixo
    s->set_agc_gain(s, 0);
    s->set_gainceiling(s, (gainceiling_t)2);
    s->set_bpc(s, 0);
    s->set_wpc(s, 0);
    s->set_raw_gma(s, 1);
    s->set_lenc(s, 0);
    s->set_hmirror(s, 0);
    s->set_vflip(s, 0);
    s->set_dcw(s, 0);
    s->set_colorbar(s, 0);
  }
}

// =============================================
// ALGORITMOS DE ANÁLISE DE IMAGEM
// =============================================

/**
 * Calcula o desvio padrão da imagem (medida de contraste)
 * Imagens claras têm alto desvio padrão, imagens com neblina têm baixo
 */
float calculateStdDev(camera_fb_t* fb) {
  if (!fb || fb->format != PIXFORMAT_GRAYSCALE) return 50.0;
  
  uint8_t *buf = fb->buf;
  int w = fb->width;
  int h = fb->height;
  
  // Verifica se a imagem tem tamanho válido
  if (w < 10 || h < 10) return 50.0;

  // Define margens para evitar bordas da imagem
  int marginX = w / 8;
  int marginY = h / 8;
  
  // Calcula a média dos pixels
  unsigned long sum = 0;
  unsigned long count = 0;

  for (int y = marginY; y < h - marginY; y += 1) {
    for (int x = marginX; x < w - marginX; x += 1) {
      sum += buf[y * w + x];
      count++;
    }
  }

  // Verifica se temos pixels suficientes para análise
  if (count < 1000) return 50.0;
  float mean = (float)sum / (float)count;

  // Calcula a variância
  double var = 0.0;
  for (int y = marginY; y < h - marginY; y += 1) {
    for (int x = marginX; x < w - marginX; x += 1) {
      double diff = (double)buf[y * w + x] - mean;
      var += diff * diff;
    }
  }
  
  // Calcula desvio padrão e retorna valor normalizado
  var /= (double)count;
  float std = sqrt(var);
  
  return constrain(std, 15.0, 95.0);
}

/**
 * Calcula a densidade de bordas usando operador Sobel
 * Imagens claras têm muitas bordas, imagens com neblina têm poucas
 */
float calculateEdgeDensity(camera_fb_t* fb) {
  if (!fb || fb->format != PIXFORMAT_GRAYSCALE) return 0.3;
  
  uint8_t *buf = fb->buf;
  int w = fb->width;
  int h = fb->height;
  
  if (w < 10 || h < 10) return 0.3;

  int edges = 0;
  int total = 0;
  
  // Threshold otimizado para detecção de bordas - valor mais alto detecta menos bordas
  const int edgeThreshold = 180;
  
  // Define área de análise (evita bordas da imagem)
  int marginX = w / 6;
  int marginY = h / 6;
  int step = 3;  // Passo para melhor performance
  
  // Processa a imagem procurando bordas
  for (int y = marginY + 1; y < h - marginY - 1; y += step) {
    for (int x = marginX + 1; x < w - marginX - 1; x += step) {
      // Aplica operador Sobel para detecção de bordas
      int gx = -buf[(y-1)*w + (x-1)] - 2*buf[y*w + (x-1)] - buf[(y+1)*w + (x-1)]
               + buf[(y-1)*w + (x+1)] + 2*buf[y*w + (x+1)] + buf[(y+1)*w + (x+1)];
      
      int gy = -buf[(y-1)*w + (x-1)] - 2*buf[(y-1)*w + x] - buf[(y-1)*w + (x+1)]
               + buf[(y+1)*w + (x-1)] + 2*buf[(y+1)*w + x] + buf[(y+1)*w + (x+1)];
      
      int mag = abs(gx) + abs(gy);

      // Conta como borda se magnitude superar o threshold
      if (mag > edgeThreshold) edges++;
      total++;
    }
  }

  // Calcula densidade (proporção de pixels que são bordas)
  if (total < 1000) return 0.3;
  float dens = (float)edges / (float)total;
  
  return constrain(dens, 0.05, 0.95);
}

/**
 * Combina contraste e bordas para calcular nível de neblina
 * Usa interpolação linear entre os pontos calibrados
 */
float calculateFogLevelCombined() {
  // Retorna 50% se sistema não estiver calibrado
  if (!isCalibrated) return 50.0;
  
  float stdDevProgress = 0.0, edgeProgress = 0.0;
  
  // Calcula progresso baseado no contraste
  if (stdDevClear > stdDevFog) {
    stdDevProgress = (stdDevClear - currentStdDev) / (stdDevClear - stdDevFog);
  }
  
  // Calcula progresso baseado nas bordas
  if (edgeClear > edgeFog) {
    edgeProgress = (edgeClear - currentEdgeDensity) / (edgeClear - edgeFog);
  }
  
  // Garante que os valores estão entre 0 e 1
  stdDevProgress = constrain(stdDevProgress, 0.0, 1.0);
  edgeProgress = constrain(edgeProgress, 0.0, 1.0);
  
  // Combina os dois fatores (70% contraste, 30% bordas)
  float combined = (stdDevProgress * 0.7 + edgeProgress * 0.3) * 100.0;
  
  return constrain(combined, 0, 100);
}

/**
 * Aplica filtro de média móvel para suavizar as medições
 * Evita flutuações bruscas e torna as leituras mais estáveis
 */
float applyStabilization(float newFogLevel, float newStdDev, float newEdge) {
  // Adiciona novos valores ao histórico
  fogLevelHistory[historyIndex] = newFogLevel;
  stdDevHistory[historyIndex] = newStdDev;
  edgeHistory[historyIndex] = newEdge;
  historyIndex = (historyIndex + 1) % MOVING_AVERAGE_SIZE;
  
  // Calcula médias móveis
  float fogSum = 0.0, stdDevSum = 0.0, edgeSum = 0.0;
  for(int i = 0; i < MOVING_AVERAGE_SIZE; i++) {
    fogSum += fogLevelHistory[i];
    stdDevSum += stdDevHistory[i];
    edgeSum += edgeHistory[i];
  }
  
  float avgFog = fogSum / MOVING_AVERAGE_SIZE;
  float avgStdDev = stdDevSum / MOVING_AVERAGE_SIZE;
  float avgEdge = edgeSum / MOVING_AVERAGE_SIZE;
  
  // Verifica se as medições estão estáveis
  float fogChange = abs(avgFog - newFogLevel);
  float stdDevChange = abs(avgStdDev - newStdDev);
  float edgeChange = abs(avgEdge - newEdge);
  
  // Se estável por várias medições, usa a média
  if (fogChange < 8.0 && stdDevChange < 10.0 && edgeChange < 0.12) {
    stableCount++;
    if (stableCount > 2) {
      lastStableFogLevel = avgFog;
      return avgFog;
    }
  } else {
    stableCount = 0;
  }
  
  // Suavização progressiva em caso de mudanças
  float smoothed = (lastStableFogLevel * 0.7) + (newFogLevel * 0.3);
  lastStableFogLevel = smoothed;
  return smoothed;
}

// =============================================
// FUNÇÕES AUXILIARES E UTILITÁRIOS
// =============================================

/**
 * Delay seguro que não bloqueia outras tasks
 */
void safeDelayMs(uint32_t ms) {
  vTaskDelay(pdMS_TO_TICKS(ms));
}

/**
 * Registra eventos do sistema no arquivo de log
 */
void logSystemEvent(const String &event) {
  if (!sdCardAvailable) return;
  
  File file = SD_MMC.open(SYSTEM_LOG_FILENAME, FILE_APPEND);
  if (!file) return;
  
  String logEntry = getDateTimeString() + " - " + event;
  file.println(logEntry);
  file.close();
  
  Serial.println("📝 " + logEntry);
}

/**
 * Garante que o arquivo CSV tenha cabeçalho correto
 * Se o arquivo não existir, cria com cabeçalho
 */
void ensureLogHeader() {
  if (!sdCardAvailable) return;
  
  // Verifica se precisa criar cabeçalho (arquivo novo)
  if (!SD_MMC.exists(LOG_FILENAME)) {
    File file = SD_MMC.open(LOG_FILENAME, FILE_WRITE);
    if (file) {
      // Cabeçalho atualizado com informações do sensor
      file.println("timestamp,std_dev,edge_density,fog_level,fog_status,visibility,temperature,humidity,dew_point,temp_dew_diff,condensation_risk,image_filename,auto_adjust,system_uptime");
      file.close();
      Serial.println("📝 Cabeçalho do arquivo de log criado com sucesso");
    }
  } else {
    Serial.println("📝 Arquivo de log já existe - mantendo dados históricos");
  }
}

/**
 * Obtém hora atual formatada (HH:MM:SS)
 * Usa NTP se disponível, caso contrário usa millis() desde inicialização
 */
String getTimeString() {
  struct tm timeinfo;
  if (!getLocalTime(&timeinfo)) {
    // Fallback: calcula tempo desde inicialização
    unsigned long s = millis() / 1000;
    int h = (s / 3600) % 24;
    int m = (s / 60) % 60;
    int sec = s % 60;
    char buf[16];
    sprintf(buf, "%02d:%02d:%02d", h, m, sec);
    return String(buf);
  } else {
    // Horário real via NTP
    char buf[32];
    sprintf(buf, "%02d:%02d:%02d", timeinfo.tm_hour, timeinfo.tm_min, timeinfo.tm_sec);
    return String(buf);
  }
}

/**
 * Obtém data e hora completas para timestamp
 * Formato: YYYY_MM_DD_HH-MM-SS
 */
String getDateTimeString() {
  struct tm timeinfo;
  if (!getLocalTime(&timeinfo)) {
    // Fallback: tempo relativo desde inicialização
    unsigned long totalSeconds = millis() / 1000;
    int days = totalSeconds / 86400;
    int hours = (totalSeconds % 86400) / 3600;
    int minutes = (totalSeconds % 3600) / 60;
    int seconds = totalSeconds % 60;
    
    char buf[32];
    sprintf(buf, "D%03d_%02d-%02d-%02d", days, hours, minutes, seconds);
    return String(buf);
  } else {
    // Timestamp real com data/hora
    char buf[32];
    sprintf(buf, "%04d_%02d_%02d_%02d-%02d-%02d", 
            timeinfo.tm_year + 1900, timeinfo.tm_mon + 1, timeinfo.tm_mday,
            timeinfo.tm_hour, timeinfo.tm_min, timeinfo.tm_sec);
    return String(buf);
  }
}

/**
 * Obtém tempo de atividade do sistema em formato legível
 */
String getUptimeString() {
  unsigned long totalSeconds = millis() / 1000;
  int days = totalSeconds / 86400;
  int hours = (totalSeconds % 86400) / 3600;
  int minutes = (totalSeconds % 3600) / 60;
  int seconds = totalSeconds % 60;
  
  char buf[32];
  if (days > 0) {
    sprintf(buf, "%dd %02d:%02d:%02d", days, hours, minutes, seconds);
  } else {
    sprintf(buf, "%02d:%02d:%02d", hours, minutes, seconds);
  }
  return String(buf);
}

/**
 * Converte nível de neblina para status descritivo
 */
String getFogStatus(float level) {
  if (!isCalibrated) return "Não Calibrado";
  if (level < 20) return "🌫️ Baixa";
  if (level < 40) return "🌫️ Moderada";
  if (level < 60) return "🌫️ Alta";
  if (level < 80) return "🌫️ Muito Alta";
  return "🌫️ Extremamente Alta";
}

/**
 * Converte nível de neblina para visibilidade estimada
 */
String getVisibilityStatus(float level) {
  if (!isCalibrated) return "Indeterminada";
  if (level < 20) return "👁️ Excelente";
  if (level < 40) return "👁️ Boa";
  if (level < 60) return "👁️ Moderada";
  if (level < 80) return "👁️ Baixa";
  return "👁️ Muito Baixa";
}

/**
 * Salva dados da medição atual no arquivo CSV
 * Inclui informações do sensor HTU21D
 */
void saveMeasurementData(const String &imagePath) {
  if (!sdCardAvailable) return;
  
  File file = SD_MMC.open(LOG_FILENAME, FILE_APPEND);
  if (!file) {
    Serial.println("❌ Erro ao abrir arquivo de log para escrita");
    return;
  }
  
  // Formata linha CSV com todas as informações
  String csvLine = 
    getDateTimeString() + "," +
    String(currentStdDev, 1) + "," +
    String(currentEdgeDensity, 3) + "," +
    String(fogLevel, 1) + "," +
    currentFogStatus + "," +
    currentVisibility + "," +
    String(currentTemperature, 1) + "," +
    String(currentHumidity, 1) + "," +
    String(currentDewPoint, 1) + "," +
    String(tempDewDifference, 1) + "," +
    condensationRisk + "," +
    imagePath + "," +
    (autoAdjustEnabled ? "AUTO" : "MANUAL") + "," +
    getUptimeString();
  
  file.println(csvLine);
  file.close();
  
  Serial.println("💾 Dados salvos: " + csvLine);
}

/**
 * Salva imagem no cartão SD com timestamp
 * Retorna caminho do arquivo se bem-sucedido, string vazia se falhar
 */
String saveImageToSD() {
  if (!sdCardAvailable || !cameraReady) return "";
  
  // Desabilita watchdog temporariamente para evitar reinício durante escrita
  disableCore0WDT();
  
  String filename = "/images/original_" + getDateTimeString() + ".jpg";
  
  if (xSemaphoreTake(cameraMux, pdMS_TO_TICKS(5000)) == pdTRUE) {
    camera_fb_t *fb = esp_camera_fb_get();
    if (!fb) {
      Serial.println("❌ Falha ao capturar imagem");
      xSemaphoreGive(cameraMux);
      enableCore0WDT();
      return "";
    }
    
    File file = SD_MMC.open(filename.c_str(), FILE_WRITE);
    if (!file) {
      Serial.println("❌ Erro ao criar arquivo de imagem");
      esp_camera_fb_return(fb);
      xSemaphoreGive(cameraMux);
      enableCore0WDT();
      return "";
    }
    
    size_t bytesWritten = file.write(fb->buf, fb->len);
    file.close();
    esp_camera_fb_return(fb);
    xSemaphoreGive(cameraMux);
    
    enableCore0WDT();
    
    if (bytesWritten != fb->len) {
      Serial.println("❌ Escrita incompleta da imagem");
      return "";
    }
    
    Serial.printf("📸 Imagem salva: %d bytes, %s\n", bytesWritten, filename.c_str());
    return filename;
  }
  
  enableCore0WDT();
  return "";
}

/**
 * Carrega dados de calibração do arquivo no SD card
 */
bool loadCalibration() {
  if (!sdCardAvailable) return false;
  
  File file = SD_MMC.open(CALIBRATION_FILENAME, FILE_READ);
  if (!file) {
    Serial.println("📄 Arquivo de calibração não encontrado - usando valores padrão");
    return false;
  }
  
  String line = file.readStringUntil('\n');
  file.close();
  
  // Formato esperado: stdDevClear,stdDevFog,edgeClear,edgeFog
  int comma1 = line.indexOf(',');
  int comma2 = line.indexOf(',', comma1 + 1);
  int comma3 = line.indexOf(',', comma2 + 1);
  
  if (comma1 == -1 || comma2 == -1 || comma3 == -1) {
    Serial.println("❌ Formato inválido no arquivo de calibração");
    return false;
  }
  
  stdDevClear = line.substring(0, comma1).toFloat();
  stdDevFog = line.substring(comma1 + 1, comma2).toFloat();
  edgeClear = line.substring(comma2 + 1, comma3).toFloat();
  edgeFog = line.substring(comma3 + 1).toFloat();
  
  clearCalibrated = (stdDevClear > 0 && edgeClear > 0);
  fogCalibrated = (stdDevFog > 0 && edgeFog > 0);
  isCalibrated = clearCalibrated && fogCalibrated;
  
  Serial.printf("📄 Calibração carregada: Clear(SD:%.1f, E:%.3f) Fog(SD:%.1f, E:%.3f)\n",
                stdDevClear, edgeClear, stdDevFog, edgeFog);
  return true;
}

/**
 * Salva dados de calibração no arquivo do SD card
 */
bool saveCalibration() {
  if (!sdCardAvailable) return false;
  
  File file = SD_MMC.open(CALIBRATION_FILENAME, FILE_WRITE);
  if (!file) {
    Serial.println("❌ Erro ao criar arquivo de calibração");
    return false;
  }
  
  String calData = 
    String(stdDevClear, 2) + "," +
    String(stdDevFog, 2) + "," +
    String(edgeClear, 4) + "," +
    String(edgeFog, 4);
  
  file.println(calData);
  file.close();
  
  Serial.println("💾 Calibração salva: " + calData);
  return true;
}

// =============================================
// SISTEMA DE GERENCIAMENTO DE ARQUIVOS
// =============================================

/**
 * Gera HTML para o navegador de arquivos ordenado do mais recente para o mais antigo
 */
String getFileBrowserHTML() {
  if (!sdCardAvailable) {
    return "<div class='card error'><h3>❌ SD Card Indisponível</h3><p>Verifique o cartão SD e reinicie o sistema</p></div>";
  }
  
  String html = "<div class='card'>";
  html += "<h3>📁 Navegador de Arquivos SD</h3>";
  html += "<div class='file-browser'>";
  
  File root = SD_MMC.open("/images");
  if (!root) {
    html += "<div class='error'><p>❌ Erro ao acessar pasta /images</p></div>";
    return html + "</div></div>";
  }
  
  if (!root.isDirectory()) {
    html += "<div class='error'><p>❌ /images não é um diretório válido</p></div>";
    root.close();
    return html + "</div></div>";
  }
  
  // Coleta todos os arquivos primeiro para ordenação
  struct FileInfo {
    String name;
    size_t size;
    String fullPath;
  };
  
  std::vector<FileInfo> files;
  File file = root.openNextFile();
  
  while (file) {
    if (!file.isDirectory()) {
      String fileName = String(file.name());
      if (fileName.endsWith(".jpg") || fileName.endsWith(".JPG")) {
        files.push_back({fileName, file.size(), "/images/" + fileName});
      }
    }
    file = root.openNextFile();
  }
  root.close();
  
  // Ordena do mais recente para o mais antigo (assume que nomes têm timestamp)
  std::sort(files.begin(), files.end(), [](const FileInfo &a, const FileInfo &b) {
    return a.name > b.name; // Ordem decrescente
  });
  
  html += "<div class='file-list'>";
  html += "<div class='file-header'>";
  html += "<span>📄 Nome do Arquivo</span>";
  html += "<span>📏 Tamanho</span>";
  html += "<span>⚡ Ações</span>";
  html += "</div>";
  
  int fileCount = 0;
  for (const auto &fileInfo : files) {
    if (fileCount >= 100) break; // Limite de 100 arquivos
    
    html += "<div class='file-item'>";
    html += "<span class='file-name'>" + fileInfo.name + "</span>";
    html += "<span class='file-size'>" + String(fileInfo.size / 1024.0, 1) + " KB</span>";
    html += "<span class='file-actions'>";
    html += "<button class='btn-download' onclick=\"downloadFile('" + fileInfo.fullPath + "')\">⬇️ Baixar</button>";
    html += "<button class='btn-delete' onclick=\"deleteFile('" + fileInfo.fullPath + "')\">🗑️ Excluir</button>";
    html += "</span>";
    html += "</div>";
    fileCount++;
  }
  
  if (fileCount == 0) {
    html += "<div class='no-files'><p>📭 Nenhuma imagem encontrada no diretório /images</p>";
    html += "<p>As imagens são salvas automaticamente a cada 30 segundos</p></div>";
  } else {
    html += "<div class='file-count'><p>📊 Total de " + String(fileCount) + " arquivos listados</p></div>";
  }
  
  html += "</div>";
  html += "</div>";
  html += "</div>";
  
  return html;
}

// =============================================
// CONFIGURAÇÃO DO SERVIDOR WEB COMPLETO
// =============================================

/**
 * Configura todas as rotas do servidor web
 */
void setupWebServer() {
  server.enableCORS(true);

  // Página principal
  server.on("/", HTTP_GET, []() {
    server.send(200, "text/html", getHTMLPage());
  });

  // Stream da imagem atual
  server.on("/current-image", HTTP_GET, []() {
    if (!cameraReady) {
      server.send(503, "text/plain", "Câmera indisponível");
      return;
    }
    
    if (xSemaphoreTake(cameraMux, pdMS_TO_TICKS(3000)) == pdTRUE) {
      camera_fb_t *fb = esp_camera_fb_get();
      if (!fb) {
        xSemaphoreGive(cameraMux);
        server.send(500, "text/plain", "Erro na captura");
        return;
      }
      server.send_P(200, "image/jpeg", (const char*)fb->buf, fb->len);
      esp_camera_fb_return(fb);
      xSemaphoreGive(cameraMux);
    } else {
      server.send(503, "text/plain", "Câmera ocupada");
    }
  });

  // Status do sistema em JSON
  server.on("/status", HTTP_GET, []() {
    server.send(200, "application/json", cachedJsonResponse);
  });

  // Controle do flash
  server.on("/flash", HTTP_POST, []() {
    flashState = !flashState;
    digitalWrite(4, flashState ? HIGH : LOW);
    updateCachedJson();
    server.send(200, "application/json", "{\"success\":true,\"flashState\":\"" + String(flashState ? "LIGADO" : "DESLIGADO") + "\"}");
  });

  // Calibração
  server.on("/calibrate", HTTP_POST, []() {
    String type = server.arg("type");
    bool success = false;
    String message = "";
    
    bool previousAutoState = autoAdjustEnabled;
    autoAdjustEnabled = false;
    applyCameraSettings(false);
    safeDelayMs(500);
    
    if (type == "clear") {
      stdDevClear = currentStdDev;
      edgeClear = currentEdgeDensity;
      clearCalibrated = true;
      success = true;
      message = "✅ Ponto SEM neblina calibrado (0%) - Contraste: " + String(currentStdDev, 1) + ", Bordas: " + String(currentEdgeDensity, 3);
    } else if (type == "fog") {
      stdDevFog = currentStdDev;
      edgeFog = currentEdgeDensity;
      fogCalibrated = true;
      success = true;
      message = "✅ Ponto COM neblina calibrado (100%) - Contraste: " + String(currentStdDev, 1) + ", Bordas: " + String(currentEdgeDensity, 3);
    } else {
      message = "❌ Tipo de calibração inválido";
    }
    
    autoAdjustEnabled = previousAutoState;
    applyCameraSettings(autoAdjustEnabled);
    
    if (clearCalibrated && fogCalibrated) {
      isCalibrated = true;
      message += " | 🎉 Sistema totalmente calibrado!";
      if (sdCardAvailable) {
        saveCalibration();
      }
    }
    
    updateCachedJson();
    server.send(200, "application/json", 
                String("{\"success\":") + (success ? "true" : "false") + 
                ",\"message\":\"" + message + "\"}");
  });

  // Reset calibração
  server.on("/resetCalibration", HTTP_POST, []() {
    stdDevClear = 75.0;
    stdDevFog = 35.0;
    edgeClear = 0.65;
    edgeFog = 0.25;
    clearCalibrated = fogCalibrated = isCalibrated = false;
    
    if (sdCardAvailable && SD_MMC.exists(CALIBRATION_FILENAME)) {
      SD_MMC.remove(CALIBRATION_FILENAME);
    }
    
    updateCachedJson();
    server.send(200, "application/json", "{\"success\":true,\"message\":\"🔧 Calibração resetada para valores padrão\"}");
  });

  // Alternar ajuste automático
  server.on("/toggleAutoAdjust", HTTP_POST, []() {
    autoAdjustEnabled = !autoAdjustEnabled;
    applyCameraSettings(autoAdjustEnabled);
    
    if (sdCardAvailable) {
      saveCalibration();
    }
    
    updateCachedJson();
    server.send(200, "application/json", 
                String("{\"success\":true,\"autoAdjust\":") + (autoAdjustEnabled ? "true" : "false") + 
                ",\"message\":\"🎚️ Modo de ajuste " + (autoAdjustEnabled ? "AUTO ativado" : "MANUAL ativado") + "\"}");
  });

  // Captura snapshot
  server.on("/snapshot", HTTP_GET, []() {
    if (!cameraReady) {
      server.send(503, "text/plain", "Câmera indisponível");
      return;
    }
    
    if (xSemaphoreTake(cameraMux, pdMS_TO_TICKS(3000)) == pdTRUE) {
      camera_fb_t *fb = esp_camera_fb_get();
      if (!fb) {
        xSemaphoreGive(cameraMux);
        server.send(500, "text/plain", "Erro na captura");
        return;
      }
      
      if (sdCardAvailable) {
        String ts = getDateTimeString();
        String fname = "/images/snapshot_" + ts + ".jpg";
        saveImageToSD();
      }
      
      server.send_P(200, "image/jpeg", (const char*)fb->buf, fb->len);
      esp_camera_fb_return(fb);
      xSemaphoreGive(cameraMux);
    } else {
      server.send(503, "text/plain", "Câmera ocupada");
    }
  });

  // Navegador de arquivos
  server.on("/files", HTTP_GET, []() {
    server.send(200, "text/html", getFileBrowserHTML());
  });

  // Download de arquivo
  server.on("/download", HTTP_GET, []() {
    String filepath = server.arg("file");
    if (filepath.length() == 0) {
      server.send(400, "text/plain", "❌ Nenhum arquivo especificado");
      return;
    }
    
    if (!SD_MMC.exists(filepath)) {
      server.send(404, "text/plain", "❌ Arquivo não encontrado");
      return;
    }
    
    File file = SD_MMC.open(filepath, "r");
    if (!file) {
      server.send(500, "text/plain", "❌ Erro ao abrir arquivo");
      return;
    }
    
    String filename = filepath;
    int lastSlash = filename.lastIndexOf('/');
    if (lastSlash != -1) {
      filename = filename.substring(lastSlash + 1);
    }
    
    server.sendHeader("Content-Type", "image/jpeg");
    server.sendHeader("Content-Disposition", "attachment; filename=" + filename);
    server.streamFile(file, "image/jpeg");
    file.close();
  });

  // Exclusão de arquivo
  server.on("/delete", HTTP_POST, []() {
    String filepath = server.arg("file");
    if (filepath.length() == 0) {
      server.send(400, "application/json", "{\"success\":false,\"message\":\"❌ Nenhum arquivo especificado\"}");
      return;
    }
    
    if (!SD_MMC.exists(filepath)) {
      server.send(404, "application/json", "{\"success\":false,\"message\":\"❌ Arquivo não encontrado\"}");
      return;
    }
    
    if (SD_MMC.remove(filepath)) {
      server.send(200, "application/json", "{\"success\":true,\"message\":\"✅ Arquivo excluído com sucesso\"}");
    } else {
      server.send(500, "application/json", "{\"success\":false,\"message\":\"❌ Erro ao excluir arquivo\"}");
    }
  });

  // Download do log
  server.on("/download-log", HTTP_GET, []() {
    if (!sdCardAvailable) {
      server.send(404, "text/plain", "❌ SD Card indisponível");
      return;
    }
    
    File f = SD_MMC.open(LOG_FILENAME, "r");
    if (!f) {
      server.send(500, "text/plain", "❌ Erro ao abrir arquivo de log");
      return;
    }
    
    server.sendHeader("Content-Disposition", "attachment; filename=log_neblina.csv");
    server.streamFile(f, "text/csv");
    f.close();
  });

  // Status da calibração
  server.on("/calibration-status", HTTP_GET, []() {
    String status = "🔧 Status da Calibração: ";
    if (isCalibrated) {
      status += "✅ ATIVA - Sem Neblina[SD:" + String(stdDevClear,1) + " E:" + String(edgeClear,3) + 
                "] Com Neblina[SD:" + String(stdDevFog,1) + " E:" + String(edgeFog,3) + "]";
    } else if (clearCalibrated || fogCalibrated) {
      status += "⚠️ PARCIAL - Configure o ponto faltante";
    } else {
      status += "❌ NÃO CALIBRADO";
    }
    status += " | 🎚️ Ajuste Automático: " + String(autoAdjustEnabled ? "LIGADO" : "DESLIGADO");
    server.send(200, "text/plain", status);
  });

  // Informações de calibração
  server.on("/calibration-info", HTTP_GET, []() {
    String info = "🎯 INFORMAÇÕES DE CALIBRAÇÃO - VERSÃO 6.1\n\n";
    info += "📊 Valores Atuais da Cena:\n";
    info += "• Contraste (Desvio Padrão): " + String(currentStdDev, 1) + "\n";
    info += "• Densidade de Bordas: " + String(currentEdgeDensity, 3) + "\n";
    info += "• Temperatura: " + String(currentTemperature, 1) + "°C\n";
    info += "• Umidade: " + String(currentHumidity, 1) + "%\n";
    info += "• Ponto de Orvalho: " + String(currentDewPoint, 1) + "°C\n";
    info += "• Risco de Condensação: " + condensationRisk + "\n\n";
    
    info += "🎯 Valores de Referência Calibrados:\n";
    if (clearCalibrated) {
      info += "• SEM Neblina (0%): Contraste=" + String(stdDevClear,1) + " Bordas=" + String(edgeClear,3) + "\n";
    } else {
      info += "• SEM Neblina: NÃO CALIBRADO\n";
    }
    
    if (fogCalibrated) {
      info += "• COM Neblina (100%): Contraste=" + String(stdDevFog,1) + " Bordas=" + String(edgeFog,3) + "\n";
    } else {
      info += "• COM Neblina: NÃO CALIBRADO\n";
    }
    
    info += "\n💡 DICAS PARA CALIBRAÇÃO PRECISA:\n";
    info += "- Calibre SEM neblina em dia claro e ensolarado\n";
    info += "- Calibre COM neblina quando a visibilidade estiver reduzida\n";
    info += "- Use modo MANUAL durante a calibração para consistência\n";
    info += "- Verifique as imagens salvas para confirmar as condições\n";
    info += "- Quanto maior a diferença entre os pontos, melhor a precisão\n";
    
    server.send(200, "text/plain", info);
  });

  server.begin();
  Serial.println("🌐 Servidor web iniciado na porta 80");
}

/**
 * Atualiza o cache da resposta JSON
 */
void updateCachedJson() {
  String json = "{";
  json += "\"fogLevel\":" + String(fogLevel, 1) + ",";
  json += "\"fogStatus\":\"" + currentFogStatus + "\",";
  json += "\"visibility\":\"" + currentVisibility + "\",";
  json += "\"contrast\":\"" + String(currentStdDev,1) + "\",";
  json += "\"edgeDensity\":\"" + String(currentEdgeDensity,3) + "\",";
  json += "\"temperature\":\"" + String(currentTemperature,1) + "\",";
  json += "\"humidity\":\"" + String(currentHumidity,1) + "\",";
  json += "\"dewPoint\":\"" + String(currentDewPoint,1) + "\",";
  json += "\"tempDewDiff\":\"" + String(tempDewDifference,1) + "\",";
  json += "\"condensationRisk\":\"" + condensationRisk + "\",";
  json += "\"flashState\":\"" + String(flashState ? "LIGADO" : "DESLIGADO") + "\",";
  json += "\"lastUpdate\":\"" + getTimeString() + "\",";
  json += "\"isCalibrated\":" + String(isCalibrated ? "true":"false") + ",";
  json += "\"cameraReady\":" + String(cameraReady ? "true":"false") + ",";
  json += "\"sensorReady\":" + String(sensorReady ? "true":"false") + ",";
  json += "\"clearCalibrated\":" + String(clearCalibrated ? "true":"false") + ",";
  json += "\"fogCalibrated\":" + String(fogCalibrated ? "true":"false") + ",";
  json += "\"autoAdjustEnabled\":" + String(autoAdjustEnabled ? "true":"false") + ",";
  json += "\"stdDevClear\":" + String(stdDevClear,1) + ",";
  json += "\"stdDevFog\":" + String(stdDevFog,1) + ",";
  json += "\"edgeClear\":" + String(edgeClear,3) + ",";
  json += "\"edgeFog\":" + String(edgeFog,3);
  json += "}";
  cachedJsonResponse = json;
}

// =============================================
// INTERFACE WEB COMPLETA (HTML/CSS/JS)
// =============================================

/**
 * Gera a página HTML completa da interface web
 */
String getHTMLPage() {
  String html = R"rawliteral(
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>PI_IV_MedirNeblina_V6.1 - Monitor de Neblina</title>
    <style>
        :root {
            --primary: #2563eb;
            --primary-dark: #1d4ed8;
            --secondary: #64748b;
            --success: #10b981;
            --warning: #f59e0b;
            --danger: #ef4444;
            --dark: #1e293b;
            --light: #f8fafc;
            --gray: #94a3b8;
            --border: #e2e8f0;
        }
        
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
            color: var(--dark);
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
        }
        
        .header {
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(10px);
            padding: 25px;
            border-radius: 20px;
            box-shadow: 0 20px 40px rgba(0, 0, 0, 0.1);
            text-align: center;
            margin-bottom: 25px;
            border: 1px solid rgba(255, 255, 255, 0.2);
        }
        
        .header h1 {
            color: var(--primary);
            font-size: 2.2em;
            margin-bottom: 8px;
            font-weight: 700;
        }
        
        .header .subtitle {
            color: var(--secondary);
            font-size: 1.1em;
            font-weight: 400;
        }
        
        .card {
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(10px);
            padding: 25px;
            border-radius: 20px;
            box-shadow: 0 15px 35px rgba(0, 0, 0, 0.1);
            margin-bottom: 25px;
            border: 1px solid rgba(255, 255, 255, 0.2);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }
        
        .card:hover {
            transform: translateY(-5px);
            box-shadow: 0 25px 50px rgba(0, 0, 0, 0.15);
        }
        
        .card h2 {
            color: var(--primary);
            margin-bottom: 20px;
            font-size: 1.5em;
            font-weight: 600;
            display: flex;
            align-items: center;
            gap: 10px;
        }
        
        .grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 25px;
        }
        
        @media (max-width: 768px) {
            .grid {
                grid-template-columns: 1fr;
            }
        }
        
        .camera-container {
            position: relative;
            border-radius: 15px;
            overflow: hidden;
            background: var(--dark);
        }
        
        #currentImage {
            width: 100%;
            height: 300px;
            object-fit: cover;
            transition: opacity 0.3s ease;
        }
        
        .stats-container {
            display: flex;
            flex-direction: column;
            gap: 15px;
        }
        
        .fog-indicator {
            background: linear-gradient(90deg, #10b981, #f59e0b, #ef4444);
            height: 25px;
            border-radius: 12px;
            overflow: hidden;
            position: relative;
        }
        
        #fogBar {
            height: 100%;
            width: 50%;
            background: rgba(255, 255, 255, 0.9);
            border-radius: 12px;
            transition: width 0.8s cubic-bezier(0.4, 0, 0.2, 1);
            box-shadow: 0 2px 10px rgba(0, 0, 0, 0.2);
        }
        
        .stat-item {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 15px;
            background: rgba(248, 250, 252, 0.8);
            border-radius: 12px;
            border-left: 4px solid var(--primary);
        }
        
        .stat-item .label {
            font-weight: 600;
            color: var(--secondary);
        }
        
        .stat-item .value {
            font-weight: 700;
            font-size: 1.1em;
            color: var(--dark);
        }
        
        .metrics-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 12px;
            margin-top: 15px;
        }
        
        .metric {
            background: rgba(248, 250, 252, 0.8);
            padding: 12px;
            border-radius: 10px;
            text-align: center;
        }
        
        .metric .value {
            font-size: 1.3em;
            font-weight: 700;
            color: var(--primary);
        }
        
        .metric .label {
            font-size: 0.85em;
            color: var(--secondary);
            margin-top: 5px;
        }
        
        .sensor-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 12px;
            margin-top: 15px;
        }
        
        .sensor-card {
            background: linear-gradient(135deg, #e3f2fd, #bbdefb);
            padding: 15px;
            border-radius: 12px;
            border-left: 4px solid #2196f3;
        }
        
        .sensor-value {
            font-size: 1.4em;
            font-weight: 700;
            color: #1976d2;
            margin: 5px 0;
        }
        
        .sensor-label {
            font-size: 0.9em;
            color: #546e7a;
            font-weight: 600;
        }
        
        .risk-high { color: #e53935; font-weight: bold; }
        .risk-medium { color: #fb8c00; font-weight: bold; }
        .risk-low { color: #43a047; font-weight: bold; }
        
        .calib-status {
            padding: 15px;
            border-radius: 12px;
            text-align: center;
            font-weight: 600;
            margin: 15px 0;
        }
        
        .calib-active {
            background: rgba(16, 185, 129, 0.15);
            color: #065f46;
            border: 2px solid #10b981;
        }
        
        .calib-partial {
            background: rgba(245, 158, 11, 0.15);
            color: #92400e;
            border: 2px solid #f59e0b;
        }
        
        .calib-inactive {
            background: rgba(239, 68, 68, 0.15);
            color: #991b1b;
            border: 2px solid #ef4444;
        }
        
        .controls {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            gap: 12px;
            margin-top: 20px;
        }
        
        .btn {
            padding: 12px 20px;
            border: none;
            border-radius: 10px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
            font-size: 0.9em;
        }
        
        .btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(0, 0, 0, 0.2);
        }
        
        .btn-primary {
            background: var(--primary);
            color: white;
        }
        
        .btn-primary:hover {
            background: var(--primary-dark);
        }
        
        .btn-success {
            background: var(--success);
            color: white;
        }
        
        .btn-warning {
            background: var(--warning);
            color: white;
        }
        
        .btn-danger {
            background: var(--danger);
            color: white;
        }
        
        .btn-secondary {
            background: var(--secondary);
            color: white;
        }
        
        .tab-container {
            margin: 25px 0;
        }
        
        .tab-buttons {
            display: flex;
            gap: 10px;
            margin-bottom: 20px;
            flex-wrap: wrap;
        }
        
        .tab-button {
            padding: 12px 24px;
            background: rgba(255, 255, 255, 0.7);
            border: none;
            border-radius: 10px;
            cursor: pointer;
            font-weight: 600;
            transition: all 0.3s ease;
            color: var(--secondary);
        }
        
        .tab-button.active {
            background: var(--primary);
            color: white;
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(37, 99, 235, 0.3);
        }
        
        .tab-content {
            display: none;
        }
        
        .tab-content.active {
            display: block;
            animation: fadeIn 0.5s ease;
        }
        
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(20px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        .file-browser {
            margin-top: 20px;
        }
        
        .file-header {
            display: grid;
            grid-template-columns: 2fr 1fr 1fr;
            gap: 15px;
            padding: 15px;
            background: rgba(248, 250, 252, 0.8);
            border-radius: 10px;
            font-weight: 600;
            color: var(--secondary);
            margin-bottom: 10px;
        }
        
        .file-list {
            max-height: 400px;
            overflow-y: auto;
            border-radius: 10px;
        }
        
        .file-item {
            display: grid;
            grid-template-columns: 2fr 1fr 1fr;
            gap: 15px;
            padding: 15px;
            background: rgba(248, 250, 252, 0.8);
            border-bottom: 1px solid var(--border);
            align-items: center;
            transition: background 0.3s ease;
        }
        
        .file-item:hover {
            background: rgba(37, 99, 235, 0.05);
        }
        
        .file-item:last-child {
            border-bottom: none;
        }
        
        .file-name {
            font-family: 'Courier New', monospace;
            font-size: 0.9em;
            color: var(--dark);
        }
        
        .file-size {
            font-size: 0.9em;
            color: var(--secondary);
        }
        
        .file-actions {
            display: flex;
            gap: 8px;
        }
        
        .file-actions button {
            padding: 6px 12px;
            font-size: 0.8em;
            border: none;
            border-radius: 6px;
            cursor: pointer;
            transition: all 0.3s ease;
        }
        
        .btn-download {
            background: var(--success);
            color: white;
        }
        
        .btn-delete {
            background: var(--danger);
            color: white;
        }
        
        .no-files {
            padding: 40px;
            text-align: center;
            color: var(--secondary);
            font-style: italic;
        }
        
        .system-info {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
            margin-top: 20px;
            font-size: 0.9em;
            color: var(--secondary);
        }
        
        .info-item {
            display: flex;
            justify-content: space-between;
            padding: 10px;
            background: rgba(248, 250, 252, 0.8);
            border-radius: 8px;
        }
        
        .loading {
            opacity: 0.7;
            pointer-events: none;
        }
        
        .pulse {
            animation: pulse 1.5s infinite;
        }
        
        @keyframes pulse {
            0% { opacity: 1; }
            50% { opacity: 0.5; }
            100% { opacity: 1; }
        }
        
        .status-badge {
            display: inline-flex;
            align-items: center;
            gap: 5px;
            padding: 4px 8px;
            border-radius: 6px;
            font-size: 0.8em;
            font-weight: 600;
        }
        
        .status-online {
            background: rgba(16, 185, 129, 0.15);
            color: #065f46;
        }
        
        .status-offline {
            background: rgba(239, 68, 68, 0.15);
            color: #991b1b;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🌫️ PI_IV_MedirNeblina_V6.1</h1>
            <div class="subtitle">Sistema Inteligente de Monitoramento de Neblina - Versão 6.1</div>
            <div class="system-info">
                <div class="info-item">
                    <span>🕐 Atualização:</span>
                    <span id="dt">--:--:--</span>
                </div>
                <div class="info-item">
                    <span>📷 Câmera:</span>
                    <span id="cameraText" class="status-badge status-offline">OFFLINE</span>
                </div>
                <div class="info-item">
                    <span>🌡️ Sensor:</span>
                    <span id="sensorText" class="status-badge status-offline">OFFLINE</span>
                </div>
                <div class="info-item">
                    <span>💡 Flash:</span>
                    <span id="flashState">DESLIGADO</span>
                </div>
                <div class="info-item">
                    <span>🎚️ Ajuste:</span>
                    <span id="autoAdjustState">MANUAL</span>
                </div>
            </div>
        </div>

        <div class="tab-container">
            <div class="tab-buttons">
                <button class="tab-button active" onclick="showTab('monitor')">📊 Monitor ao Vivo</button>
                <button class="tab-button" onclick="showTab('files')">📁 Gerenciar Arquivos</button>
                <button class="tab-button" onclick="showTab('calibration')">🔧 Calibração</button>
            </div>

            <!-- ABA MONITOR -->
            <div id="monitor" class="tab-content active">
                <div class="grid">
                    <div class="card">
                        <h2>🎥 Visualização da Câmera</h2>
                        <div class="camera-container">
                            <img id="currentImage" src="/current-image" alt="Visualização ao vivo da câmera" 
                                 onerror="this.src='data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iNjQwIiBoZWlnaHQ9IjQ4MCIgdmlld0JveD0iMCAwIDY0MCA0ODAiIGZpbGw9Im5vbmUiIHhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8yMDAwL3N2ZyI+PHJlY3Qgd2lkdGg9IjY0MCIgaGVpZ2h0PSI0ODAiIGZpbGw9IiMxRTJBMzgiLz48cGF0aCBkPSJNMzIwIDI0MEMzMjAgMjY1LjIyOCAyOTkuMjI4IDI4NiAyNzQgMjg2QzI0OC43NzIgMjg2IDIyOCAyNjUuMjI4IDIyOCAyNDBDMjI4IDIxNC43NzIgMjQ4Ljc3MiAxOTQgMjc0IDE5NEMyOTkuMjI4IDE5NCAzMjAgMjE0Ljc3MiAzMjAgMjQwWiIgZmlsbD0iIzk0QTNCOCIvPjxwYXRoIGQ9Ik0zNzYgMTk0SDQ0OEM0NjEuMjU0IDE5NCA0NzIgMjA0Ljc0NiA0NzIgMjE4VjMwNkM0NzIgMzE5LjI1NCA0NjEuMjU0IDMzMCA0NDggMzMwSDIyNEMyMTAuNzQ2IDMzMCAyMDAgMzE5LjI1NCAyMDAgMzA2VjIxOEMyMDAgMjA0Ljc0NiAyMTAuNzQ2IDE5NCAyMjQgMTk0SDI5MkwyOTIgMTY2SDM1MkwzNTIgMTk0SDM3NlpNMzUyIDIyNkMzNTIgMjM5LjI1NCAzNDEuMjU0IDI1MCAzMjggMjUwQzMxNC43NDYgMjUwIDMwNCAyMzkuMjU0IDMwNCAyMjZDMzA0IDIxMi43NDYgMzE0Ljc0NiAyMDIgMzI4IDIwMkMzNDEuMjU0IDIwMiAzNTIgMjEyLjc0NiAzNTIgMjI2WiIgZmlsbD0iIzk0QTNCOCIvPjwvc3ZnPg=='">
                        </div>
                        <div class="controls">
                            <button class="btn btn-primary" onclick="toggleFlash()">
                                <span id="flashIcon">💡</span>
                                <span id="flashText">Ligar Flash</span>
                            </button>
                            <button class="btn btn-secondary" onclick="toggleAutoAdjust()">
                                <span id="adjustIcon">🎚️</span>
                                <span id="adjustText">Auto: OFF</span>
                            </button>
                            <button class="btn btn-success" onclick="captureSnapshot()">
                                📸 Capturar
                            </button>
                        </div>
                    </div>

                    <div class="card">
                        <h2>📊 Status da Neblina</h2>
                        <div class="stats-container">
                            <div class="fog-indicator">
                                <div id="fogBar"></div>
                            </div>
                            
                            <div class="stat-item">
                                <span class="label">🌫️ Nível de Neblina:</span>
                                <span class="value" id="fogLevel">--%</span>
                            </div>
                            
                            <div class="stat-item">
                                <span class="label">📈 Status:</span>
                                <span class="value" id="fogStatus">--</span>
                            </div>
                            
                            <div class="stat-item">
                                <span class="label">👁️ Visibilidade:</span>
                                <span class="value" id="visibility">--</span>
                            </div>

                            <div class="metrics-grid">
                                <div class="metric">
                                    <div class="value" id="contrastValue">--</div>
                                    <div class="label">Contraste (DP)</div>
                                </div>
                                <div class="metric">
                                    <div class="value" id="edgeValue">--</div>
                                    <div class="label">Dens. Bordas</div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>

                <div class="grid">
                    <div class="card">
                        <h2>🌡️ Sensor Ambiental HTU21D</h2>
                        <div class="sensor-grid">
                            <div class="sensor-card">
                                <div class="sensor-label">🌡️ Temperatura</div>
                                <div class="sensor-value" id="temperatureValue">-- °C</div>
                            </div>
                            <div class="sensor-card">
                                <div class="sensor-label">💧 Umidade</div>
                                <div class="sensor-value" id="humidityValue">-- %</div>
                            </div>
                            <div class="sensor-card">
                                <div class="sensor-label">💧 Ponto de Orvalho</div>
                                <div class="sensor-value" id="dewPointValue">-- °C</div>
                            </div>
                            <div class="sensor-card">
                                <div class="sensor-label">⚠️ Risco de Condensação</div>
                                <div class="sensor-value" id="condensationRisk">--</div>
                            </div>
                        </div>
                        <div class="stat-item" style="margin-top: 15px;">
                            <span class="label">📊 Diferença T-Orvalho:</span>
                            <span class="value" id="tempDewDiff">-- °C</span>
                        </div>
                    </div>

                    <div class="card">
                        <h2>🔧 Status do Sistema</h2>
                        <div id="calibrationDisplay" class="calib-status calib-inactive">
                            ⚠️ Sistema não calibrado
                        </div>
                        <div class="controls">
                            <button class="btn btn-warning" onclick="calibrate('clear')">
                                🌞 Calibrar Sem Neblina
                            </button>
                            <button class="btn btn-warning" onclick="calibrate('fog')">
                                🌫️ Calibrar Com Neblina
                            </button>
                            <button class="btn btn-danger" onclick="resetCalibration()">
                                🔄 Reset Calibração
                            </button>
                        </div>
                    </div>
                </div>
            </div>

            <!-- ABA ARQUIVOS -->
            <div id="files" class="tab-content">
                <div class="card">
                    <h2>📁 Gerenciamento de Arquivos</h2>
                    <div class="controls">
                        <button class="btn btn-primary" onclick="refreshFiles()">
                            🔄 Atualizar Lista
                        </button>
                        <button class="btn btn-success" onclick="downloadLog()">
                            📥 Baixar Log Completo
                        </button>
                    </div>
                    <div id="fileBrowserContent">
                        Carregando arquivos...
                    </div>
                </div>
            </div>

            <!-- ABA CALIBRAÇÃO -->
            <div id="calibration" class="tab-content">
                <div class="card">
                    <h2>🎯 Sistema de Calibração</h2>
                    
                    <div class="stats-container">
                        <div class="stat-item">
                            <span class="label">🌞 Ponto SEM Neblina:</span>
                            <span class="value" id="calibClearStatus">Não configurado</span>
                        </div>
                        <div class="stat-item">
                            <span class="label">🌫️ Ponto COM Neblina:</span>
                            <span class="value" id="calibFogStatus">Não configurado</span>
                        </div>
                        <div class="stat-item">
                            <span class="label">📊 Status do Sistema:</span>
                            <span class="value" id="calibSystemStatus">Não calibrado</span>
                        </div>
                    </div>

                    <div class="controls">
                        <button class="btn btn-warning" onclick="calibrate('clear')">
                            🌞 Calibrar SEM Neblina
                        </button>
                        <button class="btn btn-warning" onclick="calibrate('fog')">
                            🌫️ Calibrar COM Neblina
                        </button>
                        <button class="btn btn-secondary" onclick="showCalibrationInfo()">
                            ℹ️ Info Detalhada
                        </button>
                        <button class="btn btn-danger" onclick="resetCalibration()">
                            🔄 Reset
                        </button>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <script>
        let currentTab = 'monitor';
        let imageUpdateInterval;
        let statusUpdateInterval;

        function showTab(tabName) {
            document.querySelectorAll('.tab-content').forEach(tab => {
                tab.classList.remove('active');
            });
            
            document.querySelectorAll('.tab-button').forEach(btn => {
                btn.classList.remove('active');
            });
            
            document.getElementById(tabName).classList.add('active');
            event.target.classList.add('active');
            
            currentTab = tabName;
            
            if (tabName === 'files') {
                loadFileBrowser();
            }
        }

        function updateStatus() {
            fetch('/status')
                .then(response => response.json())
                .then(data => {
                    // Atualiza dados de neblina
                    document.getElementById('fogLevel').textContent = data.fogLevel + '%';
                    document.getElementById('fogBar').style.width = data.fogLevel + '%';
                    document.getElementById('fogStatus').textContent = data.fogStatus;
                    document.getElementById('visibility').textContent = data.visibility;
                    
                    // Atualiza métricas da imagem
                    document.getElementById('contrastValue').textContent = data.contrast;
                    document.getElementById('edgeValue').textContent = data.edgeDensity;
                    
                    // Atualiza dados do sensor
                    document.getElementById('temperatureValue').textContent = data.temperature + ' °C';
                    document.getElementById('humidityValue').textContent = data.humidity + ' %';
                    document.getElementById('dewPointValue').textContent = data.dewPoint + ' °C';
                    document.getElementById('condensationRisk').textContent = data.condensationRisk;
                    document.getElementById('tempDewDiff').textContent = data.tempDewDiff + ' °C';
                    
                    // Atualiza status do sistema
                    document.getElementById('dt').textContent = data.lastUpdate;
                    document.getElementById('flashState').textContent = data.flashState;
                    
                    document.getElementById('cameraText').textContent = data.cameraReady ? 'ONLINE' : 'OFFLINE';
                    document.getElementById('cameraText').className = data.cameraReady ? 
                        'status-badge status-online' : 'status-badge status-offline';
                    
                    document.getElementById('sensorText').textContent = data.sensorReady ? 'ONLINE' : 'OFFLINE';
                    document.getElementById('sensorText').className = data.sensorReady ? 
                        'status-badge status-online' : 'status-badge status-offline';
                    
                    document.getElementById('autoAdjustState').textContent = data.autoAdjustEnabled ? 'AUTO' : 'MANUAL';
                    document.getElementById('adjustText').textContent = data.autoAdjustEnabled ? 'Auto: ON' : 'Auto: OFF';
                    
                    updateCalibrationDisplay(data);
                })
                .catch(error => {
                    console.error('Erro ao atualizar status:', error);
                    document.getElementById('cameraText').textContent = 'ERRO';
                    document.getElementById('cameraText').className = 'status-badge status-offline';
                });
        }

        function updateCalibrationDisplay(data) {
            const clearStatus = document.getElementById('calibClearStatus');
            const fogStatus = document.getElementById('calibFogStatus');
            const systemStatus = document.getElementById('calibSystemStatus');
            const calibDisplay = document.getElementById('calibrationDisplay');
            
            if (data.clearCalibrated) {
                clearStatus.textContent = '✅ Configurado';
                clearStatus.style.color = '#10b981';
            } else {
                clearStatus.textContent = '❌ Não configurado';
                clearStatus.style.color = '#ef4444';
            }
            
            if (data.fogCalibrated) {
                fogStatus.textContent = '✅ Configurado';
                fogStatus.style.color = '#10b981';
            } else {
                fogStatus.textContent = '❌ Não configurado';
                fogStatus.style.color = '#ef4444';
            }
            
            if (data.isCalibrated) {
                systemStatus.textContent = '✅ Sistema Calibrado';
                systemStatus.style.color = '#10b981';
                calibDisplay.textContent = '✅ Sistema calibrado e pronto';
                calibDisplay.className = 'calib-status calib-active';
            } else if (data.clearCalibrated || data.fogCalibrated) {
                systemStatus.textContent = '⚠️ Calibração Parcial';
                systemStatus.style.color = '#f59e0b';
                calibDisplay.textContent = '⚠️ Calibração parcial - configure o ponto faltante';
                calibDisplay.className = 'calib-status calib-partial';
            } else {
                systemStatus.textContent = '❌ Não Calibrado';
                systemStatus.style.color = '#ef4444';
                calibDisplay.textContent = '⚠️ Sistema não calibrado';
                calibDisplay.className = 'calib-status calib-inactive';
            }
        }

        function updateImage() {
            const img = document.getElementById('currentImage');
            img.src = '/current-image?t=' + new Date().getTime();
        }

        function toggleFlash() {
            fetch('/flash', { method: 'POST' })
                .then(response => response.json())
                .then(data => {
                    if (data.success) {
                        updateStatus();
                    }
                });
        }

        function toggleAutoAdjust() {
            fetch('/toggleAutoAdjust', { method: 'POST' })
                .then(response => response.json())
                .then(data => {
                    if (data.success) {
                        updateStatus();
                    }
                });
        }

        function captureSnapshot() {
            const btn = event.target;
            const originalText = btn.innerHTML;
            
            btn.innerHTML = '⏳ Capturando...';
            btn.classList.add('loading');
            
            fetch('/snapshot')
                .then(response => {
                    if (response.ok) {
                        alert('✅ Snapshot capturado e salvo com sucesso!');
                    } else {
                        alert('❌ Erro ao capturar snapshot');
                    }
                })
                .catch(error => {
                    alert('❌ Erro de conexão ao capturar snapshot');
                })
                .finally(() => {
                    btn.innerHTML = originalText;
                    btn.classList.remove('loading');
                });
        }

        function calibrate(type) {
            const name = type === 'clear' ? 'SEM neblina' : 'COM neblina';
            
            if (!confirm(`Confirma calibração ${name}?\n\nCertifique-se de que a cena está ${type === 'clear' ? 'totalmente limpa' : 'com neblina visível'} antes de confirmar.`)) {
                return;
            }
            
            const formData = new FormData();
            formData.append('type', type);
            
            fetch('/calibrate', {
                method: 'POST',
                body: formData
            })
            .then(response => response.json())
            .then(data => {
                alert(data.message);
                updateStatus();
            })
            .catch(error => {
                alert('❌ Erro na calibração: ' + error);
            });
        }

        function resetCalibration() {
            if (!confirm('⚠️ Confirma reset total da calibração?\n\nTodos os pontos calibrados serão perdidos.')) {
                return;
            }
            
            fetch('/resetCalibration', { method: 'POST' })
                .then(response => response.json())
                .then(data => {
                    alert(data.message);
                    updateStatus();
                })
                .catch(error => {
                    alert('❌ Erro ao resetar calibração');
                });
        }

        function showCalibrationInfo() {
            fetch('/calibration-info')
                .then(response => response.text())
                .then(data => {
                    alert(data);
                })
                .catch(error => {
                    alert('❌ Erro ao carregar informações');
                });
        }

        function loadFileBrowser() {
            const content = document.getElementById('fileBrowserContent');
            content.innerHTML = '<div class="pulse">Carregando arquivos...</div>';
            
            fetch('/files')
                .then(response => response.text())
                .then(html => {
                    content.innerHTML = html;
                })
                .catch(error => {
                    content.innerHTML = '<div class="error">❌ Erro ao carregar arquivos</div>';
                });
        }

        function refreshFiles() {
            loadFileBrowser();
        }

        function downloadFile(filepath) {
            window.open('/download?file=' + encodeURIComponent(filepath), '_blank');
        }

        function deleteFile(filepath) {
            if (!confirm(`🗑️ Confirma exclusão do arquivo?\n${filepath}`)) {
                return;
            }
            
            const formData = new FormData();
            formData.append('file', filepath);
            
            fetch('/delete', {
                method: 'POST',
                body: formData
            })
            .then(response => response.json())
            .then(data => {
                alert(data.message);
                if (data.success) {
                    loadFileBrowser();
                }
            })
            .catch(error => {
                alert('❌ Erro ao excluir arquivo');
            });
        }

        function downloadLog() {
            window.open('/download-log', '_blank');
        }

        // Inicialização
        document.addEventListener('DOMContentLoaded', function() {
            updateStatus();
            updateImage();
            
            statusUpdateInterval = setInterval(updateStatus, 3000);
            imageUpdateInterval = setInterval(updateImage, 4000);
            
            if (currentTab === 'files') {
                loadFileBrowser();
            }
        });

        // Cleanup ao sair da página
        window.addEventListener('beforeunload', function() {
            if (statusUpdateInterval) clearInterval(statusUpdateInterval);
            if (imageUpdateInterval) clearInterval(imageUpdateInterval);
        });
    </script>
</body>
</html>
)rawliteral";

  return html;
}

// =============================================
// TASKS DO FREERTOS
// =============================================

/**
 * Task do servidor web
 */
void serverTask(void *pvParameters) {
  while (true) {
    server.handleClient();
    vTaskDelay(pdMS_TO_TICKS(10));
  }
}

/**
 * Task de medições principais
 */
void measurementTask(void *pvParameters) {
  TickType_t lastWake = xTaskGetTickCount();
  unsigned long lastSensorRead = 0;
  
  while (true) {
    if (!cameraReady) {
      recoverCamera();
    } else {
      if (xSemaphoreTake(cameraMux, pdMS_TO_TICKS(1500)) == pdTRUE) {
        sensor_t * s = esp_camera_sensor_get();
        
        s->set_pixformat(s, PIXFORMAT_GRAYSCALE);
        s->set_framesize(s, FRAMESIZE_VGA);
        safeDelayMs(400);
        
        camera_fb_t * fb = esp_camera_fb_get();
        if (fb) {
          currentStdDev = calculateStdDev(fb);
          currentEdgeDensity = calculateEdgeDensity(fb);
          esp_camera_fb_return(fb);
        } else {
          cameraReady = false;
        }
        
        s->set_pixformat(s, PIXFORMAT_JPEG);
        safeDelayMs(100);
        xSemaphoreGive(cameraMux);

        if (isCalibrated) {
          float rawFogLevel = calculateFogLevelCombined();
          fogLevel = applyStabilization(rawFogLevel, currentStdDev, currentEdgeDensity);
        } else {
          fogLevel = 50.0;
        }

        currentFogStatus = getFogStatus(fogLevel);
        currentVisibility = getVisibilityStatus(fogLevel);

        // Log no serial
        String calStatus = isCalibrated ? "CAL" : "NCAL";
        String modeStatus = autoAdjustEnabled ? "AUTO" : "MANUAL";
        
        Serial.printf("[%s] 🌫️%.1f%% | %s | %s | 📊 SD:%.1f 🎯 E:%.3f %s %s\n",
                     getTimeString().c_str(), fogLevel, currentFogStatus.c_str(), 
                     currentVisibility.c_str(), currentStdDev, currentEdgeDensity,
                     calStatus.c_str(), modeStatus.c_str());

        updateCachedJson();
      }
    }
    
    // Leitura do sensor a cada 5 segundos
    unsigned long currentTime = millis();
    if (sensorReady && currentTime - lastSensorRead >= SENSOR_READ_INTERVAL_MS) {
      float temp = readTemperature();
      float hum = readHumidity();
      
      if (temp != currentTemperature || hum != currentHumidity) {
        applySensorStabilization(temp, hum);
        
        Serial.printf("🌡️ Sensor: %.1f°C | 💧 %.1f%% | 💧 Orvalho: %.1f°C | ⚠️ %s\n",
                     currentTemperature, currentHumidity, currentDewPoint, condensationRisk.c_str());
      }
      lastSensorRead = currentTime;
    }
    
    vTaskDelayUntil(&lastWake, pdMS_TO_TICKS(MEASUREMENT_INTERVAL_MS));
  }
}

/**
 * Task de salvamento
 */
void saveTask(void *pvParameters) {
  TickType_t lastWake = xTaskGetTickCount();
  
  while (true) {
    vTaskDelayUntil(&lastWake, pdMS_TO_TICKS(SAVE_INTERVAL_MS));

    if (!sdCardAvailable || !cameraReady) continue;

    if (xSemaphoreTake(cameraMux, pdMS_TO_TICKS(2000)) != pdTRUE) continue;

    camera_fb_t *fb = esp_camera_fb_get();
    if (!fb) {
      xSemaphoreGive(cameraMux);
      cameraReady = false;
      continue;
    }

    String timestamp = getDateTimeString();
    String originalFile = "/images/original_" + timestamp + ".jpg";

    if (saveImageToSD()) {
      saveMeasurementData(originalFile);
    }

    esp_camera_fb_return(fb);
    xSemaphoreGive(cameraMux);
    vTaskDelay(pdMS_TO_TICKS(50));
  }
}

// =============================================
// SETUP PRINCIPAL
// =============================================

void setup() {
  WRITE_PERI_REG(RTC_CNTL_BROWN_OUT_REG, 0);
  
  Serial.begin(115200);
  delay(500);
  Serial.println();
  Serial.println("🌫️===================================================");
  Serial.println("   PI_IV_MedirNeblina_V6.1 - Sistema Inicializando");
  Serial.println("   Monitor Inteligente de Neblina com ESP32-CAM + HTU21D");
  Serial.println("===================================================");

  systemStartTime = getDateTimeString();
  Serial.println("🕐 Inicialização: " + systemStartTime);

  disableCore0WDT();
  disableCore1WDT();
  esp_task_wdt_deinit();

  for(int i = 0; i < MOVING_AVERAGE_SIZE; i++) {
    fogLevelHistory[i] = 50.0;
    stdDevHistory[i] = 50.0;
    edgeHistory[i] = 0.30;
    tempHistory[i] = 25.0;
    humHistory[i] = 50.0;
  }

  cameraMux = xSemaphoreCreateMutex();
  i2cMux = xSemaphoreCreateMutex();
  
  Serial.println("🔄 Iniciando sequência de inicialização...");
  
  // NOVA ORDEM: SD → Câmera → Sensor
  sdCardAvailable = initSDCard();
  Serial.printf("💾 SD Card: %s\n", sdCardAvailable ? "DISPONÍVEL" : "INDISPONÍVEL");

  if (sdCardAvailable) {
    logSystemEvent("✅ SISTEMA INICIALIZADO - PI_IV_MedirNeblina_V6.1");
    ensureLogHeader();
    loadCalibration();
  }

  cameraReady = initCamera();
  
  sensorReady = initI2C();
  if (sensorReady) {
    resetHTU21D();
    safeDelayMs(100);
    
    for(int i = 0; i < MOVING_AVERAGE_SIZE; i++) {
      tempHistory[i] = readTemperature();
      humHistory[i] = readHumidity();
      safeDelayMs(50);
    }
    
    float temp = readTemperature();
    float hum = readHumidity();
    applySensorStabilization(temp, hum);
  }

  setupWiFi();
  setupWebServer();

  xTaskCreatePinnedToCore(serverTask, "ServidorWeb", 6 * 1024, NULL, 1, NULL, 1);
  xTaskCreatePinnedToCore(measurementTask, "Medicoes", 8 * 1024, NULL, 2, NULL, 1);
  xTaskCreatePinnedToCore(saveTask, "Salvamento", 16 * 1024, NULL, 1, NULL, 0);

  systemInitialized = true;
  
  enableCore0WDT();
  WRITE_PERI_REG(RTC_CNTL_BROWN_OUT_REG, 1);
  
  Serial.println("🎉 Sistema PI_IV_MedirNeblina_V6.1 totalmente inicializado e operacional!");
  Serial.println("📍 Acesse: http://" + WiFi.localIP().toString() + " para interface web");
  Serial.println("🌫️===================================================");
}

void loop() {
  delay(10000);
}