package ec.edu.epn.primeraapp

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.Image
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.material3.Button
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.tooling.preview.Preview
import androidx.compose.ui.unit.dp
import androidx.navigation.compose.NavHost
import androidx.navigation.compose.composable
import androidx.navigation.compose.rememberNavController
import ec.edu.epn.primeraapp.ui.theme.PrimeraAppTheme

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            PrimeraAppTheme {
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    Navegacion(modifier = Modifier.padding(innerPadding))
                }
            }
        }
    }
}

// Define las dos pantallas de la app y cómo se pasa de una a otra.
@Composable
fun Navegacion(modifier: Modifier = Modifier) {
    val navController = rememberNavController()
    NavHost(
        navController = navController,
        startDestination = "principal",
        modifier = modifier
    ) {
        composable("principal") {
            PantallaPrincipal(onVerInfo = { navController.navigate("info") })
        }
        composable("info") {
            PantallaInfo(onVolver = { navController.popBackStack() })
        }
    }
}

// Pantalla principal: imagen, nombre del estudiante y un saludo al pulsar el botón.
@Composable
fun PantallaPrincipal(onVerInfo: () -> Unit, modifier: Modifier = Modifier) {
    // Estado: cuando uno de estos valores cambia, Compose redibuja la pantalla.
    var texto by remember { mutableStateOf("") }
    var nombreSaludado by remember { mutableStateOf("") }

    Column(
        modifier = modifier
            .fillMaxSize()
            .padding(24.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.spacedBy(16.dp)
    ) {
        Image(
            painter = painterResource(R.drawable.robot_estudiante),
            contentDescription = stringResource(R.string.descripcion_imagen),
            modifier = Modifier.size(200.dp)
        )
        Text(
            text = stringResource(R.string.nombre_estudiante),
            style = MaterialTheme.typography.headlineSmall
        )
        OutlinedTextField(
            value = texto,
            onValueChange = { texto = it },
            label = { Text(stringResource(R.string.etiqueta_campo)) },
            singleLine = true
        )
        Button(
            onClick = { nombreSaludado = texto.trim() },
            enabled = texto.isNotBlank()
        ) {
            Text(stringResource(R.string.boton_saludar))
        }
        if (nombreSaludado.isNotEmpty()) {
            Text(
                text = stringResource(R.string.saludo, nombreSaludado),
                style = MaterialTheme.typography.titleMedium,
                textAlign = TextAlign.Center
            )
        }
        OutlinedButton(onClick = onVerInfo) {
            Text(stringResource(R.string.boton_ver_info))
        }
    }
}

// Segunda pantalla: datos del taller y botón para volver.
@Composable
fun PantallaInfo(onVolver: () -> Unit, modifier: Modifier = Modifier) {
    Column(
        modifier = modifier
            .fillMaxSize()
            .padding(24.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.spacedBy(16.dp, Alignment.CenterVertically)
    ) {
        Text(
            text = stringResource(R.string.titulo_info),
            style = MaterialTheme.typography.headlineSmall
        )
        Text(stringResource(R.string.info_materia))
        Text(stringResource(R.string.info_universidad))
        Text(stringResource(R.string.info_taller), textAlign = TextAlign.Center)
        Button(onClick = onVolver) {
            Text(stringResource(R.string.boton_volver))
        }
    }
}

@Preview(showBackground = true)
@Composable
fun PantallaPrincipalPreview() {
    PrimeraAppTheme {
        PantallaPrincipal(onVerInfo = {})
    }
}
