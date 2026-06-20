// Sistema de Inventario - JS principal
document.addEventListener("DOMContentLoaded", function () {
    // Auto-cierre de alertas tras 5 segundos
    setTimeout(function () {
        document.querySelectorAll(".alert").forEach(function (alerta) {
            const instancia = bootstrap.Alert.getOrCreateInstance(alerta);
            instancia.close();
        });
    }, 5000);
});
