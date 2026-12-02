# Guion visual — Flexión de secciones doblemente armadas

Versión de pizarra progresiva. Convención: tracción positiva, compresión negativa; flexión positiva y N=0. Ejemplo de sección 300×550 mm, d=500 mm, d′=60 mm, 4Ø25 y 2Ø20; f′c=25 MPa, fy=420 MPa, Es=200 GPa. Modelo de bloque equivalente del ACI 318-08; no constituye una verificación normativa integral chilena.

## Dirección visual

- Izquierda: geometría y evidencia física. Derecha: hasta cinco líneas de derivación, reveladas sucesivamente. Las líneas que conservan su posición y contenido no se borran. Una marca dorada indica la última línea del bloque.
- Un cambio de página se reserva para un cambio de objetivo algebraico; conservar al menos una ecuación puente cuando sea útil. No comprimir una deducción completa en una única fórmula larga.
- El reloj proviene de Kokoro em_alex a velocidad 0.98; cada bloque dura lo que requiere su narración. No acelerar ni recortar la voz. Verificar fotogramas a 390 px de ancho y resolución nativa 1920×1080 a 60 fps.
- Las ecuaciones de este documento son estados de la pizarra, no meros resultados aislados. El criterio de aprobación es que se pueda seguir el cálculo sin reconstruir de memoria las fórmulas previas.

## 01. De la carga a la flexión

**Evidencia visual:** Viga apoyada, deformada exagerada; fibras superior e inferior.

### Fragmento 1

**Narración:** Una viga apoyada se curva al recibir cargas verticales. La deformada que veremos está exagerada para que podamos distinguirla.

**Pizarra:**

Sin ecuaciones: observar primero la figura.


### Fragmento 2

**Narración:** Al curvarse hacia abajo, las fibras superiores se acortan y las inferiores se alargan. La sección plana gira; no se rompe en dos piezas.

**Pizarra:**

$$
\varepsilon_{\rm sup}<0,\quad\varepsilon_{\rm inf}>0
$$


### Fragmento 3

**Narración:** La compresión y la tracción son tensiones longitudinales internas, no fuerzas externas adicionales. El momento flector es su resultante respecto de un punto de la sección.

**Pizarra:**

$$
\varepsilon_{\rm sup}<0,\quad\varepsilon_{\rm inf}>0
$$

$$
N=\int_A\sigma\,dA=0
$$

$$
M=\int_A\sigma(y)(y-y_0)\,dA
$$


## 02. ¿Por qué colocar acero arriba?

**Evidencia visual:** Comparar refuerzo inferior y doble refuerzo; no asumir compresión arriba.

### Fragmento 1

**Narración:** En una sección simplemente armada, el acero inferior resiste la tracción y el hormigón superior aporta la compresión. Despreciamos la resistencia a tracción del hormigón en el estado nominal.

**Pizarra:**

Sin ecuaciones: observar primero la figura.


### Fragmento 2

**Narración:** En una sección doblemente armada agregamos barras cerca de la cara superior. Aumenta la capacidad de compresión disponible cuando las dimensiones están limitadas.

**Pizarra:**

Sin ecuaciones: observar primero la figura.


### Fragmento 3

**Narración:** La armadura superior no siempre está comprimida. Depende del sentido de flexión y de la profundidad del eje neutro. Analizaremos momento positivo sin fuerza axial.

**Pizarra:**

$$
N=0
$$

$$
\varepsilon'_s<0,\ =0,\ \mathrm{o}\ >0
$$


## 03. Geometría y áreas de refuerzo

**Evidencia visual:** Sección acotada y áreas de cada capa.

### Fragmento 1

**Narración:** Medimos la profundidad desde la cara superior: be es el ancho, hache la altura, de la profundidad efectiva al centro de las barras inferiores y de prima la profundidad al centro de las superiores.

**Pizarra:**

$$
0<d'<d<h
$$

$$
b=300,\quad h=550
$$

$$
d=500,\quad d'=60
$$


### Fragmento 2

**Narración:** El área de una barra circular es pi por el cuadrado del diámetro dividido por cuatro. Sumamos todas las barras de cada capa.

**Pizarra:**

$$
A_{\rm barra}=\frac{\pi D^2}{4}
$$

$$
A_s=\sum_i A_i
$$


### Fragmento 3

**Narración:** La sección de ejemplo tiene trescientos milímetros de ancho y quinientos cincuenta de alto. Cuatro barras de veinticinco abajo, dos de veinte arriba.

**Pizarra:**

$$
A_{\rm barra}=\frac{\pi D^2}{4}
$$

$$
A_s=4\frac{\pi(25)^2}{4}
$$

$$
A_s=1963.50\ \mathrm{mm}^2
$$

$$
A'_s=2\frac{\pi(20)^2}{4}
$$

$$
A'_s=628.32\ \mathrm{mm}^2
$$


## 04. Compatibilidad: secciones planas

**Evidencia visual:** Recta de deformaciones; identificar eje neutro, fibra extrema y pendiente.

### Fragmento 1

**Narración:** La hipótesis de Bernoulli afirma que las secciones planas permanecen planas. Por adherencia perfecta el acero y el hormigón a igual profundidad tienen igual deformación longitudinal.

**Pizarra:**

Sin ecuaciones: observar primero la figura.


### Fragmento 2

**Narración:** El eje neutro está a profundidad ce, donde la deformación es cero. La pendiente del diagrama es la curvatura. Adoptamos tracción positiva y compresión negativa.

**Pizarra:**

$$
\varepsilon(c)=0
$$

$$
\varepsilon(y)=\kappa(y-c)
$$


### Fragmento 3

**Narración:** Para la resistencia nominal, fijamos la deformación extrema del hormigón en menos cero coma cero cero tres. Sustituimos y despejamos la curvatura.

**Pizarra:**

$$
\varepsilon(c)=0
$$

$$
\varepsilon(y)=\kappa(y-c)
$$

$$
\varepsilon(0)=-\kappa c
$$

$$
-0.003=-\kappa c
$$


### Fragmento 4

**Narración:** Por lo tanto, la curvatura vale cero coma cero cero tres sobre ce. Esto no describe toda la respuesta desde carga cero: es la condición límite nominal.

**Pizarra:**

$$
\varepsilon(c)=0
$$

$$
\varepsilon(y)=\kappa(y-c)
$$

$$
\varepsilon(0)=-\kappa c
$$

$$
-0.003=-\kappa c
$$

$$
\kappa=\frac{0.003}{c}
$$


## 05. Deformación del acero inferior

**Evidencia visual:** Triángulo inferior de deformaciones; variar c sin cambiar las hipótesis.

### Fragmento 1

**Narración:** Buscamos la deformación a la profundidad de. El triángulo desde el eje neutro hasta esa barra tiene altura de menos ce.

**Pizarra:**

$$
\kappa=\frac{0.003}{c}
$$

$$
\frac{\varepsilon_s}{d-c}=\frac{0.003}{c}
$$


### Fragmento 2

**Narración:** Al multiplicar por de menos ce obtenemos la ecuación buscada. Mientras de sea mayor que ce la deformación será positiva.

**Pizarra:**

$$
\kappa=\frac{0.003}{c}
$$

$$
\frac{\varepsilon_s}{d-c}=\frac{0.003}{c}
$$

$$
\varepsilon_s=\frac{0.003}{c}(d-c)
$$


### Fragmento 3

**Narración:** Al aumentar ce disminuye la deformación inferior. Esto importa porque la resistencia del acero y el factor de reducción dependen de ella.

**Pizarra:**

$$
\kappa=\frac{0.003}{c}
$$

$$
\frac{\varepsilon_s}{d-c}=\frac{0.003}{c}
$$

$$
\varepsilon_s=\frac{0.003}{c}(d-c)
$$

$$
\varepsilon_s=0.003\left(\frac{d}{c}-1\right)
$$


## 06. Deformación del acero superior

**Evidencia visual:** Recta de deformación cruzando la armadura superior; distinguir los tres signos.

### Fragmento 1

**Narración:** Aplicamos la misma recta en la profundidad de prima, sin inventar una segunda hipótesis.

**Pizarra:**

$$
\varepsilon'_s=\kappa(d'-c)
$$

$$
\kappa=\frac{0.003}{c}
$$


### Fragmento 2

**Narración:** Si ce supera de prima, el acero superior se comprime. Si ce es menor, se tracciona. Si coinciden, la deformación es cero.

**Pizarra:**

$$
\varepsilon'_s=\kappa(d'-c)
$$

$$
\kappa=\frac{0.003}{c}
$$

$$
\varepsilon'_s=0.003\frac{d'-c}{c}
$$


### Fragmento 3

**Narración:** La deformación superior generalmente es menor en magnitud que la extrema del hormigón. No podemos suponer que alcanzó la fluencia.

**Pizarra:**

$$
\varepsilon'_s=\kappa(d'-c)
$$

$$
\kappa=\frac{0.003}{c}
$$

$$
\varepsilon'_s=0.003\frac{d'-c}{c}
$$

$$
\varepsilon'_s=-0.003\left(1-\frac{d'}{c}\right)
$$


## 07. Ley constitutiva del acero

**Evidencia visual:** Curva bilineal, distinguir tramo elástico y meseta.

### Fragmento 1

**Narración:** La tensión es el módulo de elasticidad multiplicado por la deformación mientras el acero permanezca elástico. El modelo elastoplástico perfecto limita la tensión a más o menos la tensión de fluencia.

**Pizarra:**

$$
f_i=E_s\varepsilon_i\quad(|\varepsilon_i|\leq\varepsilon_y)
$$

$$
f_i=\pm f_y\quad(|\varepsilon_i|\geq\varepsilon_y)
$$

$$
\varepsilon_y=f_y/E_s
$$


### Fragmento 2

**Narración:** Con módulo de doscientos mil megapascales y fluencia de cuatrocientos veinte, la deformación de fluencia vale cero coma cero cero dos uno.

**Pizarra:**

$$
f_i=E_s\varepsilon_i\quad(|\varepsilon_i|\leq\varepsilon_y)
$$

$$
f_i=\pm f_y\quad(|\varepsilon_i|\geq\varepsilon_y)
$$

$$
\varepsilon_y=f_y/E_s
$$

$$
\varepsilon_y=\frac{420}{200000}
$$

$$
\varepsilon_y=0.0021
$$


### Fragmento 3

**Narración:** La misma ley sirve para las barras inferiores y superiores. La función de saturación conserva el signo.

**Pizarra:**

$$
f_i=\max(-f_y,\min(f_y,E_s\varepsilon_i))
$$

$$
\varepsilon_i\leq-\varepsilon_y:\quad f_i=-f_y
$$

$$
|\varepsilon_i|<\varepsilon_y:\quad f_i=E_s\varepsilon_i
$$

$$
\varepsilon_i\geq\varepsilon_y:\quad f_i=f_y
$$


## 08. ¿Cuándo fluye la armadura superior?

**Evidencia visual:** Variar c hasta el umbral de fluencia superior.

### Fragmento 1

**Narración:** Para que el acero superior fluya en compresión, su deformación debe ser igual o más negativa que menos la deformación de fluencia.

**Pizarra:**

$$
\varepsilon'_s\leq-\varepsilon_y
$$

$$
-0.003(1-d'/c)\leq-\varepsilon_y
$$

$$
0.003(1-d'/c)\geq\varepsilon_y
$$


### Fragmento 2

**Narración:** Despejamos ce. Esta desigualdad supone que la deformación de fluencia es menor que cero coma cero cero tres y que de prima es positiva.

**Pizarra:**

$$
0.003(1-d'/c)\geq\varepsilon_y
$$

$$
1-\frac{d'}{c}\geq\frac{\varepsilon_y}{0.003}
$$

$$
\frac{d'}{c}\leq 1-\frac{\varepsilon_y}{0.003}
$$

$$
c\geq\frac{d'}{1-\varepsilon_y/0.003}
$$


### Fragmento 3

**Narración:** Para de prima igual a sesenta milímetros, el umbral es doscientos milímetros. Por debajo, puede estar comprimido sin haber fluido.

**Pizarra:**

$$
c\geq\frac{d'}{1-\varepsilon_y/0.003}
$$

$$
c_y'=\frac{60}{1-0.0021/0.003}
$$

$$
c_y'=200\ \mathrm{mm}
$$


## 09. El bloque equivalente de Whitney

**Evidencia visual:** Distribución real esquemática frente al bloque equivalente.

### Fragmento 1

**Narración:** La distribución real de tensión del hormigón comprimido no es rectangular. El bloque equivalente representa una resultante aproximada en el estado nominal.

**Pizarra:**

Sin ecuaciones: observar primero la figura.


### Fragmento 2

**Narración:** El ACI tres dieciocho de dos mil ocho usa intensidad de cero coma ochenta y cinco efe ce prima y profundidad a igual a beta uno por ce.

**Pizarra:**

$$
q=0.85f'_c
$$

$$
a=\beta_1c
$$


### Fragmento 3

**Narración:** Beta uno vale cero coma ochenta y cinco hasta veintiocho megapascales; después disminuye con un límite inferior de cero coma sesenta y cinco.

**Pizarra:**

$$
q=0.85f'_c
$$

$$
a=\beta_1c
$$

$$
\beta_1=0.85\quad(f'_c\leq28\ \mathrm{MPa})
$$

$$
\beta_1=\max(0.65,0.85-0.05\frac{f'_c-28}{7})
$$

$$
\qquad(f'_c>28\ \mathrm{MPa})
$$


## 10. Resultante de compresión

**Evidencia visual:** Resultante, centroide y brazo de palanca del rectángulo.

### Fragmento 1

**Narración:** Integramos la tensión uniforme sobre el ancho be y profundidad a. La fuerza algebraica es negativa; usaremos ce sub ce como magnitud positiva.

**Pizarra:**

$$
N_c=\int_0^a(-q)b\,dy
$$

$$
N_c=-qba
$$

$$
C_c=-N_c=qba
$$


### Fragmento 2

**Narración:** El centroide de la distribución rectangular está a mitad de a. El brazo respecto del acero inferior vale de menos a medios.

**Pizarra:**

$$
N_c=\int_0^a(-q)b\,dy
$$

$$
N_c=-qba
$$

$$
C_c=-N_c=qba
$$

$$
y_c=\frac{\int_0^a y\,dy}{\int_0^a dy}=\frac a2
$$

$$
z_c=d-\frac a2
$$


### Fragmento 3

**Narración:** No confundas la profundidad del bloque con el eje neutro. La deformación sigue siendo lineal hasta ce, mientras que el bloque equivalente termina en a.

**Pizarra:**

$$
C_c=qba
$$

$$
a=\beta_1c<c
$$

$$
y_c=a/2
$$

$$
z_c=d-a/2
$$


## 11. El acero ocupa volumen de hormigón

**Evidencia visual:** Mostrar hormigón ficticio en el área ocupada por la barra.

### Fragmento 1

**Narración:** Al calcular la resultante con el rectángulo bruto, incluimos ficticiamente hormigón en el lugar que ocupan las barras. Para no contar dos veces ese material debemos corregir la fuerza.

**Pizarra:**

$$
N_{c,\rm bruto}=-qba
$$

$$
N_{\rm ficticio}=-q A_{\rm int}
$$


### Fragmento 2

**Narración:** Si la armadura superior está completamente dentro del bloque y comprimida, su fuerza neta es su compresión menos la compresión ficticia del hormigón desplazado.

**Pizarra:**

$$
N_{c,\rm bruto}=-qba
$$

$$
N_{\rm ficticio}=-q A_{\rm int}
$$

$$
N'_{s,\rm neto}=A'_sf'_s+qA'_s
$$

$$
C'_s=-N'_{s,\rm neto}
$$

$$
C'_s=A'_s(-f'_s-q)
$$


### Fragmento 3

**Narración:** Si las barras están completamente fuera del bloque, no se descuenta hormigón. La fórmula general suma el acero y restituye el área interceptada con signo positivo.

**Pizarra:**

$$
N_{c,\rm bruto}=-qba
$$

$$
N_{i,\rm neto}=A_if_i+qA_{i,\rm int}
$$

$$
N=-qba+\sum_i N_{i,\rm neto}
$$

$$
N=-qba+\sum_i(A_if_i+qA_{i,\rm int})
$$


## 12. Intersección parcial de una barra

**Evidencia visual:** Círculo interceptado; cuerda horizontal, área y primer momento.

### Fragmento 1

**Narración:** Al desplazar el borde del bloque, una barra puede quedar parcialmente interceptada. Usamos un círculo de radio erre y u igual a la profundidad del bloque menos la profundidad del centro.

**Pizarra:**

$$
u=a-y_i
$$

$$
-r<u<r
$$


### Fragmento 2

**Narración:** La anchura de una cuerda horizontal a coordenada z es dos veces la raíz cuadrada de erre al cuadrado menos z al cuadrado. Integrarla da el área interceptada.

**Pizarra:**

$$
u=a-y_i
$$

$$
-r<u<r
$$

$$
w(z)=2\sqrt{r^2-z^2}
$$

$$
A_{\rm int}=\int_{-r}^{u}w(z)\,dz
$$


### Fragmento 3

**Narración:** La primitiva evaluada en menos erre y u da esta expresión. Fuera del intervalo, el área es cero o el área completa del círculo.

**Pizarra:**

$$
A_{\rm int}=\int_{-r}^{u}2\sqrt{r^2-z^2}\,dz
$$

$$
A_{\rm int}=r^2(\arcsin(u/r)+\pi/2)
$$

$$
\qquad+u\sqrt{r^2-u^2}
$$

$$
u\leq-r:\ A_{\rm int}=0
$$

$$
u\geq r:\ A_{\rm int}=\pi r^2
$$


### Fragmento 4

**Narración:** Para momentos exactos de la corrección parcial, integramos además la coordenada multiplicada por la cuerda. El esfuerzo de la barra sigue siendo una aproximación evaluada en su centro.

**Pizarra:**

$$
S_{\rm int}=\int_{-r}^{u}z\,w(z)\,dz
$$

$$
=\int_{-r}^{u}2z\sqrt{r^2-z^2}\,dz
$$

$$
=-\frac{2}{3}(r^2-u^2)^{3/2}
$$

$$
-r<u<r
$$

$$
|u|\geq r:\ S_{\rm int}=0
$$


## 13. Equilibrio de fuerzas

**Evidencia visual:** Diagrama de fuerzas sobre una cara de corte y suma axial.

### Fragmento 1

**Narración:** Cortamos la sección. Como no hay fuerza axial exterior, las fuerzas internas longitudinales se anulan. En el caso habitual hay una tracción inferior y dos contribuciones de compresión.

**Pizarra:**

$$
N=\sum_i N_i=0
$$

$$
N=T-C_c-C'_s
$$

$$
T-C_c-C'_s=0
$$


### Fragmento 2

**Narración:** La tracción vale el área inferior por su tensión. El hormigón aporta el ancho por la profundidad del bloque y su intensidad. Sustituimos.

**Pizarra:**

$$
T-C_c-C'_s=0
$$

$$
T=A_sf_s
$$

$$
C_c=q b\beta_1c
$$

$$
C'_s=A'_s(-f'_s-q)
$$

$$
A_sf_s=q b\beta_1c+A'_s(-f'_s-q)
$$


### Fragmento 3

**Narración:** Todas estas cantidades dependen de ce, salvo los datos geométricos y los materiales. El equilibrio determina el eje neutro, no al revés.

**Pizarra:**

$$
T(c)=A_sf_s(c)
$$

$$
C_c(c)=qb\beta_1c
$$

$$
C'_s(c)=A'_s(-f'_s(c)-q)
$$

$$
R(c)=T(c)-C_c(c)-C'_s(c)
$$

$$
R(c)=0
$$


## 14. Encontrar la raíz por bisección

**Evidencia visual:** Gráfico residual contra c, intervalo con signos opuestos.

### Fragmento 1

**Narración:** Definimos el residual como la suma algebraica de fuerzas. Evaluamos el modelo en dos valores de ce con signos opuestos. Para este ejemplo, sesenta y ciento ochenta milímetros encierran la solución.

**Pizarra:**

$$
R(c_L)R(c_R)<0
$$

$$
c_L=60,\quad c_R=180\ \mathrm{mm}
$$


### Fragmento 2

**Narración:** Evaluamos el punto medio. Si tiene el mismo signo que el extremo izquierdo, reemplazamos ese extremo; si no, reemplazamos el derecho.

**Pizarra:**

$$
R(c_L)R(c_R)<0
$$

$$
c_m=\frac{c_L+c_R}{2}
$$

$$
c_m=\frac{60+180}{2}=120\ \mathrm{mm}
$$


### Fragmento 3

**Narración:** Repetimos. El intervalo se reduce a la mitad en cada iteración. La corrección continua del área circular evita saltos artificiales del residual.

**Pizarra:**

$$
c_m=\frac{c_L+c_R}{2}
$$

$$
\Delta c_n=\frac{120\ \mathrm{mm}}{2^n}
$$

$$
R(c)\longrightarrow0
$$

$$
c\approx119.896\ \mathrm{mm}
$$


## 15. Momento nominal: brazos de palanca

**Evidencia visual:** Fuerzas internas y brazos respecto de la capa inferior.

### Fragmento 1

**Narración:** Ahora tomamos momentos respecto de la línea de acción del acero inferior. Esa fuerza tiene brazo cero. El bloque de hormigón y la armadura superior sí generan momentos.

**Pizarra:**

$$
z_c=d-a/2
$$

$$
z_s=d-d'
$$

$$
z_T=0
$$


### Fragmento 2

**Narración:** Multiplicamos cada magnitud de compresión por su brazo y sumamos. Esta fórmula usa armadura superior enteramente dentro del bloque.

**Pizarra:**

$$
z_c=d-a/2
$$

$$
z_s=d-d'
$$

$$
z_T=0
$$

$$
M_n=C_cz_c+C'_sz_s
$$

$$
M_n=C_c(d-a/2)+C'_s(d-d')
$$


### Fragmento 3

**Narración:** Si hay intersección parcial, usamos la resultante bruta y los primeros momentos de cada área desplazada. No se puede ubicar automáticamente esa corrección en el centro de la barra.

**Pizarra:**

$$
M_n=qba(d-a/2)-\sum_i M_i
$$

$$
M_i=A_if_i(d-y_i)+qJ_i
$$

$$
J_i=(d-y_i)A_{i,\rm int}-S_i
$$


## 16. Ductilidad y resistencia de diseño

**Evidencia visual:** Gráfico de phi y umbrales de deformación.

### Fragmento 1

**Narración:** El momento nominal no es la resistencia de diseño. Para una sección no pretensada con estribos, el ACI tres dieciocho de dos mil ocho establece un factor de reducción asociado a la deformación extrema de tracción.

**Pizarra:**

$$
\phi M_n\geq M_u
$$


### Fragmento 2

**Narración:** Para acero grado cuatrocientos veinte se puede usar cero coma cero cero dos como límite controlado por compresión. Desde cero coma cero cero cinco la sección es controlada por tracción.

**Pizarra:**

$$
\phi M_n\geq M_u
$$

$$
\varepsilon_t\leq0.002:\quad\phi=0.65
$$


### Fragmento 3

**Narración:** En la zona de transición se interpola linealmente. Además, las vigas no pretensadas con baja carga axial tienen una exigencia de deformación mínima de cero coma cero cero cuatro.

**Pizarra:**

$$
\varepsilon_t\leq0.002:\quad\phi=0.65
$$

$$
0.002<\varepsilon_t<0.005:
$$

$$
\phi=0.65+0.25\frac{\varepsilon_t-0.002}{0.003}
$$

$$
\varepsilon_t\geq0.004\quad\text{(viga aplicable)}
$$


### Fragmento 4

**Narración:** Si la deformación extrema alcanza cero coma cero cero cinco, fi vale cero coma noventa. No confundas ese umbral con el mínimo de cero coma cero cero cuatro.

**Pizarra:**

$$
\varepsilon_t\leq0.002:\quad\phi=0.65
$$

$$
0.002<\varepsilon_t<0.005:
$$

$$
\phi=0.65+0.25\frac{\varepsilon_t-0.002}{0.003}
$$

$$
\varepsilon_t\geq0.005:\quad\phi=0.90
$$

$$
\varepsilon_t\geq0.004\quad\text{(viga aplicable)}
$$


## 17. Ejemplo: datos y compatibilidad

**Evidencia visual:** Recta de deformaciones del ejemplo; sustituciones y tensiones.

### Fragmento 1

**Narración:** Usamos el ejemplo de trescientos por quinientos cincuenta milímetros, profundidad efectiva quinientos, de prima sesenta, hormigón de veinticinco y acero de cuatrocientos veinte.

**Pizarra:**

$$
c=119.896\ \mathrm{mm}
$$

$$
a=\beta_1c=0.85(119.896)
$$

$$
a=101.912\ \mathrm{mm}
$$


### Fragmento 2

**Narración:** Sustituimos ce en ambas ecuaciones de compatibilidad. El acero inferior está en tracción y el superior está comprimido.

**Pizarra:**

$$
\varepsilon_s=0.003(500/119.896-1)
$$

$$
\varepsilon_s=+0.009511
$$

$$
\varepsilon'_s=0.003(60/119.896-1)
$$

$$
\varepsilon'_s=-0.001499
$$


### Fragmento 3

**Narración:** El inferior fluye, el superior no. Calculamos las tensiones reales en el modelo en lugar de imponer cuatrocientos veinte a ambos.

**Pizarra:**

$$
\varepsilon_s=+0.009511>0.0021
$$

$$
f_s=+420\ \mathrm{MPa}
$$

$$
|\varepsilon'_s|=0.001499<0.0021
$$

$$
f'_s=200000(-0.00149870)
$$

$$
f'_s=-299.74\ \mathrm{MPa}
$$


## 18. Ejemplo: fuerzas y momento

**Evidencia visual:** Fuerzas equilibradas y brazos; momento nominal y de diseño.

### Fragmento 1

**Narración:** Multiplicamos área y tensión inferior. Obtenemos ochocientos veinticuatro coma sesenta y siete kilonewtons de tracción.

**Pizarra:**

$$
T=A_sf_s
$$

$$
T=1963.495(420)/1000
$$

$$
T=824.67\ \mathrm{kN}
$$


### Fragmento 2

**Narración:** Como toda el área superior está dentro del bloque, descontamos el hormigón desplazado. Ambas compresiones suman la tracción.

**Pizarra:**

$$
C_c=21.25(300)(101.912)/1000
$$

$$
C_c=649.69\ \mathrm{kN}
$$

$$
C'_s=628.319(299.74-21.25)/1000
$$

$$
C'_s=174.98\ \mathrm{kN}
$$

$$
T-C_c-C'_s\approx0
$$


### Fragmento 3

**Narración:** Los brazos son cuatrocientos cuarenta y nueve coma cero cuatro y cuatrocientos cuarenta milímetros. Multiplicamos y sumamos.

**Pizarra:**

$$
z_c=500-101.912/2=449.04\ \mathrm{mm}
$$

$$
z_s=500-60=440\ \mathrm{mm}
$$

$$
M_n=C_cz_c+C'_sz_s
$$

$$
M_n=649.69(0.44904)+174.98(0.44)
$$


### Fragmento 4

**Narración:** El momento nominal es trescientos sesenta y ocho coma setenta y tres kilonewton metro. Como la deformación supera cero coma cero cero cinco, la resistencia de diseño resulta trescientos treinta y uno coma ochenta y seis.

**Pizarra:**

$$
M_n=C_cz_c+C'_sz_s
$$

$$
M_n=649.69(0.44904)+174.98(0.44)
$$

$$
M_n=368.73\ \mathrm{kN\,m}
$$

$$
\phi=0.90\quad(\varepsilon_t=0.009511)
$$

$$
\phi M_n=331.86\ \mathrm{kN\,m}
$$


## 19. Diseño: separar dos pares internos

**Evidencia visual:** Par del hormigón y par adicional del acero.

### Fragmento 1

**Narración:** Hasta aquí analizamos armaduras conocidas. Para diseñar, podemos fijar una deformación de tracción objetivo, obtener ce y calcular el momento aportado por el bloque de hormigón.

**Pizarra:**

$$
\varepsilon_t=0.003(d/c-1)
$$

$$
c=\frac{0.003d}{0.003+\varepsilon_t}
$$

$$
C_c=q b\beta_1c
$$

$$
M_{n1}=C_c(d-a/2)
$$


### Fragmento 2

**Narración:** Si el momento nominal requerido es mayor que ese primer aporte, el momento adicional lo aporta un par formado por el acero superior y un incremento del acero inferior.

**Pizarra:**

$$
M_n=M_{n1}+M_{n2}
$$

$$
M_{n,\rm req}=M_u/\phi
$$

$$
M_{n2}=M_u/\phi-M_{n1}
$$


### Fragmento 3

**Narración:** Despejamos la fuerza de compresión adicional dividiendo por el brazo entre las dos armaduras. Luego calculamos el área superior, sin asumir fluencia.

**Pizarra:**

$$
M_{n2}=C'_s(d-d')
$$

$$
C'_s=A'_s(-f'_s-q)
$$

$$
M_{n2}=A'_s(-f'_s-q)(d-d')
$$

$$
A'_s=\frac{M_{n2}}{(d-d')(-f'_s-q)}
$$


### Fragmento 4

**Narración:** La armadura inferior se obtiene por equilibrio, usando la tensión inferior compatible. Esto es válido para el caso de compresión neta positiva y barras superiores enteramente en el bloque.

**Pizarra:**

$$
T=C_c+C'_s
$$

$$
A_sf_s=C_c+C'_s
$$

$$
A_s=\frac{C_c+C'_s}{f_s}
$$


## 20. Diseño: ejemplo con momento de 450 kN m

**Evidencia visual:** Sección de diseño esquemática; áreas requeridas antes de elegir barras.

### Fragmento 1

**Narración:** Para un momento mayorado de cuatrocientos cincuenta kilonewton metro, elegimos deformación de tracción cero coma cero cero cinco y fi cero coma noventa.

**Pizarra:**

$$
M_{n,\rm req}=450/0.90=500\ \mathrm{kN\,m}
$$

$$
c=\frac{0.003(500)}{0.003+0.005}
$$

$$
c=187.5\ \mathrm{mm}
$$

$$
a=0.85c=159.375\ \mathrm{mm}
$$


### Fragmento 2

**Narración:** El bloque aporta aproximadamente cuatrocientos veintisiete coma cero cuatro kilonewton metro. El momento restante es setenta y dos coma noventa y seis.

**Pizarra:**

$$
C_c=21.25(300)(159.375)/1000
$$

$$
C_c=1016.016\ \mathrm{kN}
$$

$$
M_{n1}=1016.016(0.4203125)
$$

$$
M_{n1}=427.044\ \mathrm{kN\,m}
$$

$$
M_{n2}=500-427.044=72.956\ \mathrm{kN\,m}
$$


### Fragmento 3

**Narración:** La tensión superior es menos cuatrocientos ocho megapascales. Calculamos su área descontando los veintiuno coma veinticinco megapascales del hormigón desplazado.

**Pizarra:**

$$
\varepsilon'_s=0.003(60/187.5-1)
$$

$$
f'_s=200000(-0.00204)=-408\ \mathrm{MPa}
$$

$$
C'_s=72.956/0.44=165.809\ \mathrm{kN}
$$

$$
A'_s=\frac{165808.94}{408-21.25}
$$

$$
A'_s=428.72\ \mathrm{mm}^2
$$


### Fragmento 4

**Narración:** La armadura inferior requerida es aproximadamente dos mil ochocientos catorce milímetros cuadrados. Elegimos barras comerciales y volvemos a analizar la sección, incluidos límites de armadura y detallamiento.

**Pizarra:**

$$
T=C_c+C'_s
$$

$$
A_s=\frac{1016015.625+165808.94}{420}
$$

$$
A_s=2813.87\ \mathrm{mm}^2
$$

$$
A'_s=428.72\ \mathrm{mm}^2
$$


## 21. Resumen: no memorizar, deducir

**Evidencia visual:** Resumen del orden lógico y limitaciones.

### Fragmento 1

**Narración:** El flujo de trabajo comienza por compatibilidad de deformaciones, continúa con la ley constitutiva, luego equilibrio de fuerzas, y finalmente equilibrio de momentos.

**Pizarra:**

$$
\varepsilon\longrightarrow f
$$

$$
N=0\longrightarrow M_n
$$


### Fragmento 2

**Narración:** La armadura de arriba puede estar comprimida sin fluir. El bloque equivalente desplaza hormigón donde hay acero. El eje neutro debe satisfacer el equilibrio.

**Pizarra:**

$$
\varepsilon\longrightarrow f
$$

$$
N=0\longrightarrow M_n
$$

$$
\phi M_n\geq M_u
$$


### Fragmento 3

**Narración:** Esta clase analiza flexión de una sección rectangular con el modelo del ACI tres dieciocho de dos mil ocho. No reemplaza las verificaciones de corte, servicio, anclaje, confinamiento ni detallamiento sísmico chileno.

**Pizarra:**

$$
\varepsilon\longrightarrow f
$$

$$
N=0\longrightarrow M_n
$$

$$
\phi M_n\geq M_u
$$

