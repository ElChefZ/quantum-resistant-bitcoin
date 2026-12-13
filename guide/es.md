# Bitcoin y las computadoras cuánticas: guía en lenguaje sencillo

13 de diciembre de 2026 · ElChefZ

*Esta guía explica, sin necesidad de conocimientos técnicos, de qué trata el estudio "Toward a Quantum-Resistant Bitcoin Architecture" (versión 2.8). Es un punto de partida y no sustituye al texto completo, que está en inglés.*

## En resumen

- **La amenaza es real, pero todavía no ha llegado.** Una computadora cuántica lo bastante grande podría falsificar las firmas digitales que protegen a bitcoin. Ninguna máquina actual se acerca, y el estudio no se arriesga a dar una fecha.
- **En diciembre de 2026 apareció una segunda amenaza, aún sin confirmar.** Varios informes describieron un ataque al mismo tipo de criptografía que no necesitaría ningún computador cuántico. No se ha publicado ningún artículo ni se ha demostrado un ataque a la curva de Bitcoin, pero las empresas que sostienen el sistema de certificados de la web empezaron a cambiar sus claves en cuestión de días.
- **La minería no es el punto débil.** La minería y las funciones hash de Bitcoin resistirían; lo vulnerable son las firmas que prueban quién es el dueño de las monedas.
- **No todas las monedas están igual de expuestas.** Una moneda es más fácil de atacar cuando la clave pública de su dueño ya apareció en la blockchain. Las estimaciones indican que cerca del 30 % de todos los bitcoins están en esa situación, en buena parte por la reutilización de direcciones.
- **Hay un camino, y cuesta espacio en el bloque.** El estudio propone ocultar las claves, añadir firmas que las computadoras cuánticas no puedan romper y planificar una migración. Las nuevas firmas son más grandes, así que cada bloque admitiría menos transacciones.
- **La razón para empezar ahora es el tiempo, no el pánico.** Las actualizaciones anteriores de Bitcoin tardaron años en diseñarse y activarse, y una migración de este tamaño probablemente tardaría más.

## Cuál es el problema

Toda billetera de bitcoin tiene dos números relacionados. La **clave privada** es secreta y funciona como la única llave de un candado. La **clave pública** se deriva de ella y funciona como el propio candado: cualquiera puede verla y comprobar que una transacción fue realmente "abierta" por su dueño. Esa comprobación es la **firma digital**.

Con computadoras comunes, hacer el camino inverso, del candado a la llave, es prácticamente imposible: llevaría muchísimo más tiempo que la edad del universo. Una **computadora cuántica** lo bastante potente, usando un método llamado algoritmo de Shor, podría lograrlo. Quien recupera una clave privada puede mover las monedas que esta protege.

Otras partes de Bitcoin se ven mucho menos afectadas. La minería y las funciones hash que enlazan los bloques solo se debilitan un poco frente a las computadoras cuánticas, y el estudio no las considera el problema urgente. El punto débil son las firmas.

## Qué tan cerca están las computadoras cuánticas

Las computadoras cuánticas se miden en **cúbits**. Los cúbits actuales cometen errores con frecuencia, así que se agrupan muchos cúbits físicos para formar un **cúbit lógico** fiable.

| | Lo que se necesita | Dónde estábamos en 2026 |
| --- | --- | --- |
| Cúbits lógicos | Menos de 1450 para romper una clave de Bitcoin | Unos 70 en las mayores demostraciones públicas |
| Cúbits físicos | Menos de 500 000 | Ninguna máquina a esa escala con la tasa de error necesaria |
| Tiempo para romper una clave | Minutos, cuando exista una máquina así | Imposible hoy |

La cifra proviene de una estimación de 2026 de investigadores de Google y coautores. El circuito exacto no se publicó; los autores lo respaldaron con una prueba criptográfica. Los requisitos han bajado mucho en la última década gracias a mejores métodos, y el hardware sigue avanzando, pero la distancia todavía es grande. El estudio, a propósito, no intenta adivinar cuándo se cerrará.

## Un segundo tipo de amenaza

A principios de diciembre de 2026, varios informes describieron una debilidad en la criptografía de curvas elípticas, la matemática en la que se apoyan las firmas de Bitcoin, que no necesitaría un computador cuántico. El costo informado fue de cientos de millones a miles de millones de dólares, lo que lo pondría al alcance de un Estado y fuera del alcance de atacantes comunes. No se ha publicado ningún artículo, no se ha nombrado ninguna curva y no se ha demostrado ningún ataque a la curva de Bitcoin. El estudio lo registra como informado, no como establecido.

Lo que vino después es informativo por sí mismo. Las empresas detrás del sistema de certificados de la web no esperaron. Cloudflare empezó a reemplazar las claves de más de cien millones de certificados, y los navegadores y Windows fijaron fechas a principios de 2027 para dejar de confiar en las antiguas. El reemplazo es una curva ordinaria más grande, no una resistente a lo cuántico, porque las firmas resistentes todavía no pueden usarse en ese sistema. Bitcoin enfrenta el mismo dilema.

## ¿Están en riesgo mis bitcoins?

Depende de si tu clave pública ya es visible. La mayoría de las direcciones muestran solo una huella (un hash) de la clave, y la clave en sí aparece en la blockchain solo cuando gastas desde esa dirección. Eso crea dos situaciones:

- **Clave ya visible ("en reposo").** El formato de dirección más antiguo, las monedas que siguen en direcciones desde las que ya se gastó (reutilización de direcciones) y las direcciones Taproot (que empiezan por bc1p) muestran la clave. Un atacante con una computadora cuántica podría trabajar en ellas sin prisa.
- **Clave revelada al gastar ("en el gasto").** Cuando envías una transacción, tu clave se hace pública durante los pocos minutos que tarda en confirmarse en un bloque. Una máquina futura lo bastante rápida podría intentar falsificar una transacción competidora en esa ventana. Ocultar las claves no resuelve esto; solo lo resuelven las firmas nuevas.

Las estimaciones disponibles indican que cerca del **30 % de todos los bitcoins** está detrás de claves ya visibles. Los estudios cuentan de forma distinta: algunos incluyen solo el formato más antiguo (cerca de 1,6 millones de BTC) y otros incluyen las direcciones reutilizadas (alrededor de 6 millones de BTC). La reutilización por sí sola explica una gran parte, y esa parte puede reducirse con mejores hábitos, sin cambiar nada en Bitcoin.

**Qué puedes hacer hoy:** no hay motivo para el pánico. Usa una billetera que te dé una dirección nueva para cada pago que recibes, evita enviar monedas de vuelta a una dirección desde la que ya gastaste y mantén actualizado el software de tu billetera. Cuando la red adopte direcciones resistentes a las computadoras cuánticas, mover las monedas a ellas será la principal protección.

## Qué propone el estudio

**¿Por qué no simplemente agrandar el candado?** Es la idea obvia, y el estudio la examina primero. Frente a un computador cuántico fracasa: llevar a Bitcoin a una curva de 384 bits en lugar de 256 elevaría el requisito solo alrededor de 1,5 veces en cubits, un escalón pequeño y no un muro. Aun así, una curva más grande vale algo, por otra razón. Conserva funciones a las que renuncian las nuevas firmas resistentes y amplía el margen frente a los ataques clásicos informados en diciembre de 2026. El estudio la trata como un puente opcional durante la transición, nunca como la respuesta.

En su lugar, el estudio separa tres tareas que requieren herramientas distintas:

| Tarea | Qué significa en la práctica | Situación |
| --- | --- | --- |
| 1. Ocultar las claves | Un nuevo tipo de dirección (propuesta BIP-360, "P2MR") que mantiene la clave pública fuera de la vista hasta que se gasta la moneda | Propuesta, no activada |
| 2. Firmar de forma segura frente a computadoras cuánticas | Nuevos tipos de firma que las computadoras cuánticas no pueden falsificar. El estudio prefiere las **firmas basadas en hash**, construidas con los mismos bloques básicos en los que Bitcoin ya confía | Propuestas en investigación |
| 3. Planificar la transición | Las billeteras pueden exigir la firma antigua y la nueva durante la transición y mantener vías de gasto de respaldo, y la comunidad debe decidir qué pasa con las monedas que nunca se muevan | Decisión abierta de la comunidad |

La tercera tarea incluye la pregunta más difícil: qué hacer con las monedas cuyos dueños nunca actualicen, incluidas monedas antiguas que pueden estar perdidas. Las opciones van desde no hacer nada, a limitar la velocidad con que pueden gastarse esas monedas, hasta congelarlas tras un plazo largo, con una forma de que los dueños reales demuestren su propiedad. El estudio expone estas opciones y sus ventajas y desventajas; no decide por la comunidad.

**Otros van en la misma dirección.** En diciembre de 2026, un grupo de colaboradores de Bitcoin Core publicó, para su discusión, un diseño que sigue la misma línea: claves ocultas, con firmas basadas en hash (SHRINCS) como protección frente a las computadoras cuánticas. Todavía es una discusión, no un código terminado.

## El costo: espacio en el bloque

Las firmas seguras frente a computadoras cuánticas son mucho más grandes que las actuales. Un bloque de Bitcoin tiene un límite de tamaño fijo, así que transacciones más grandes significan menos transacciones por bloque y, cuando la demanda es alta, comisiones más altas.

| Tipo de gasto | Tamaño frente al actual | Transacciones simples por bloque |
| --- | --- | --- |
| Hoy (Taproot) | 1× | unas 6500 |
| Opción segura más compacta estudiada | unas 1,9× | unas 3400 |
| Opción basada en hash preferida por el estudio | unas 6× | unas 1100 |
| Mayor opción basada en hash estandarizada | unas 14× | unas 470 |

La opción más compacta exige que la billetera lleve un control cuidadoso de cuántas veces se usó cada clave; un error, como restaurar una copia de seguridad antigua, podría permitir a un atacante falsificar firmas. El estudio lo trata como un riesgo que debe probarse antes de un uso amplio.

## Por qué empezar ahora

Bitcoin cambia despacio a propósito: los cambios de reglas necesitan un amplio acuerdo entre desarrolladores, operadores de nodos, mineros y usuarios. Las dos últimas grandes actualizaciones muestran el ritmo. En Taproot pasaron unos 13 meses entre el código final y la activación, en noviembre de 2021, tras años de trabajo previo de diseño, y la gente siguió adoptando el nuevo tipo de dirección durante años. Una actualización cuántica añade dos pasos que ninguna de las anteriores tuvo: elegir un nuevo esquema de firma y mover millones de monedas existentes. Uno de los coautores de la propuesta BIP-360 estimó unos siete años para la actualización completa.

Las claves que ya son visibles siguen siéndolo. Si el trabajo empieza solo cuando se anuncie una máquina capaz, esas monedas quedarían expuestas durante toda la migración.

## Lo que el estudio no afirma

- No predice cuándo existirá una computadora cuántica capaz.
- No es una recomendación de inversión y no dice si comprar, mantener o vender.
- Las propuestas que analiza son borradores e investigación, no reglas activadas, y ninguna tiene fecha de activación.
- No realizó experimentos ni pruebas de rendimiento propios; sus cifras provienen de las fuentes citadas y de un modelo pequeño y reproducible incluido en el apéndice.
- No da por establecido el ataque clásico informado en diciembre de 2026; lo trata como una posibilidad que acortaría los plazos sin cambiar qué firmas sobreviven.

## Glosario

| Término | Significado sencillo |
| --- | --- |
| Clave privada | El secreto que te permite gastar tus monedas |
| Clave pública | Derivada de la clave privada; permite a otros verificar tus firmas |
| Firma digital | Prueba, adjunta a una transacción, de que el dueño la aprobó |
| Hash | Una huella corta de un dato; fácil de calcular, prácticamente imposible de revertir |
| Reutilización de direcciones | Recibir en una dirección desde la que ya gastaste, lo que deja su clave visible |
| Cúbit / cúbit lógico | La unidad básica de una computadora cuántica / un grupo de cúbits físicos con corrección de errores |
| Soft fork | Un cambio compatible en las reglas de Bitcoin, adoptado por la red |
| BIP | Bitcoin Improvement Proposal, el formato para proponer cambios |
| Espacio en el bloque | El espacio limitado de cada bloque; las transacciones más grandes ocupan más |

## Cómo leer el estudio completo

El estudio completo es técnico y está en inglés, pero sigue el mismo orden que esta guía:

| Si quieres saber | Lee |
| --- | --- |
| Un resumen de la tesis en una página | Página 2, "Thesis at a glance" |
| Cómo el estudio clasifica la evidencia y los términos clave | Sección 1 |
| Qué necesitaría un computador cuántico, los ataques clásicos informados y para qué sirve realmente una curva más grande | Sección 2 |
| Cuántas monedas están expuestas y por qué difieren las estimaciones | Sección 3 |
| Qué firmas seguras existen y sus ventajas y desventajas | Sección 4 |
| El diseño propuesto | Sección 5 |
| El costo en espacio en el bloque | Sección 6 |
| Plazos y opciones para las monedas que nunca se muevan | Sección 7 |
| Riesgos, preguntas abiertas y la investigación que aún falta | Sección 8 |
| Qué cambió entre versiones | Sección 9 |

Cada afirmación clave del estudio está vinculada a su fuente en la tabla de referencias del final.
