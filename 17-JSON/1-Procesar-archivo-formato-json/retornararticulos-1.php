<?php
header('Content-Type: application/json; charset=utf-8');

$host = "127.0.0.1";
$port = "5432";
$usuario = "postgres";
$clave = "1234"; // Cambia esto si pusiste otra contraseña en el contenedor
$base = "pythonya";

try {
    $pdo = new PDO("pgsql:host=$host;port=$port;dbname=$base", $usuario, $clave, [
        PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
        PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
    ]);

    $stmt = $pdo->query("SELECT codigo, descripcion, precio FROM articulos ORDER BY codigo");
    $resultado = $stmt->fetchAll();

    echo json_encode($resultado, JSON_UNESCAPED_UNICODE);
} catch (PDOException $e) {
    http_response_code(500);
    echo json_encode(["error" => "Error de conexion: " . $e->getMessage()]);
}