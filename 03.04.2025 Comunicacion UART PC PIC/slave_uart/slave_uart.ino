
String datoIn;
String muestreo;
int muestreoInt, previo, conteo;

void setup() 
{
  // put your setup code here, to run once:
    Serial.begin(9600);
}

void loop() 
{
  // put your main code here, to run repeatedly:
  validar_comunicacion();
}


void validar_comunicacion()
{
  if (Serial.available()>0)
  {
      datoIn=Serial.readStringUntil('\n');
  }
  if (datoIn.startsWith("S"))
  {
      transmitir();
  }
}

void transmitir()
{

  muestreo=datoIn.substring(1, datoIn.length());
  muestreoInt=muestreo.toInt();

  conteo=millis();
  
  if (conteo-previo>=muestreoInt)
  {
    Serial.println(random(0,100));
    previo=conteo;
    delay(5);
  }
}