CREATE TABLE clientes (
    id INT PRIMARY KEY,
    nombre VARCHAR(100),
    ciudad VARCHAR(100),
    edad INT,
    genero VARCHAR(10)
);

CREATE TABLE productos (
    id INT PRIMARY KEY,
    nombre VARCHAR(100),
    categoria VARCHAR(50),
    precio DECIMAL(10, 2)
);

CREATE TABLE ventas (
    id INT PRIMARY KEY,
    cliente_id INT,
    producto_id INT,
    cantidad INT,
    fecha DATE,
    FOREIGN KEY (cliente_id) REFERENCES clientes(id),
    FOREIGN KEY (producto_id) REFERENCES productos(id)
);

-- === CLIENTES ===
INSERT INTO clientes (id, nombre, ciudad, edad, genero) VALUES
(1, 'Mario Pérez', 'Bogotá', 28, 'M'),
(2, 'Daniela Rojas', 'Medellín', 24, 'F'),
(3, 'José Castillo', 'Cali', 40, 'M'),
(4, 'Paula Torres', 'Cartagena', 35, 'F'),
(5, 'Andrés Suárez', 'Barranquilla', 31, 'M'),
(6, 'Valentina Mejía', 'Bogotá', 27, 'F'),
(7, 'Camilo Duarte', 'Cali', 33, 'M'),
(8, 'Sara Fernández', 'Medellín', 29, 'F'),
(9, 'Julián Gómez', 'Bucaramanga', 45, 'M'),
(10, 'Natalia Romero', 'Santa Marta', 22, 'F');

-- === PRODUCTOS ===
INSERT INTO productos (id, nombre, categoria, precio) VALUES
(1, 'Sudadera Deportiva', 'Ropa', 95000.00),
(2, 'Tenis de Montaña', 'Calzado', 180000.00),
(3, 'Botella Térmica 1L', 'Accesorios', 22000.00),
(4, 'Pantalón Cargo', 'Ropa', 105000.00),
(5, 'Gorra Plana', 'Accesorios', 25000.00),
(6, 'Camiseta Técnica', 'Ropa', 65000.00),
(7, 'Smartwatch Fitness', 'Tecnología', 210000.00),
(8, 'Audífonos Inalámbricos', 'Tecnología', 175000.00),
(9, 'Bolso de Gimnasio', 'Accesorios', 70000.00),
(10, 'Sandalias Urbanas', 'Calzado', 95000.00);

-- === VENTAS ===
INSERT INTO ventas (id, cliente_id, producto_id, cantidad, fecha) VALUES
(1, 1, 1, 1, '2025-01-05'),
(2, 2, 2, 1, '2025-01-10'),
(3, 3, 3, 2, '2025-02-02'),
(4, 4, 4, 1, '2025-02-15'),
(5, 5, 5, 3, '2025-03-01'),
(6, 6, 6, 2, '2025-03-10'),
(7, 7, 7, 1, '2025-03-25'),
(8, 8, 8, 1, '2025-04-05'),
(9, 9, 9, 2, '2025-04-15'),
(10, 10, 10, 1, '2025-04-25'),
(11, 1, 6, 1, '2025-05-05'),
(12, 2, 5, 1, '2025-05-10'),
(13, 3, 7, 1, '2025-05-20'),
(14, 4, 8, 1, '2025-06-01'),
(15, 5, 3, 2, '2025-06-10'),
(16, 6, 2, 1, '2025-06-20'),
(17, 7, 9, 1, '2025-07-05'),
(18, 8, 4, 2, '2025-07-10'),
(19, 9, 1, 1, '2025-08-01'),
(20, 10, 10, 2, '2025-08-15'),
(21, 1, 8, 1, '2025-09-01'),
(22, 2, 7, 1, '2025-09-10'),
(23, 3, 9, 1, '2025-09-20'),
(24, 4, 5, 1, '2025-09-25'),
(25, 5, 2, 1, '2025-10-01'),
(26, 6, 1, 2, '2025-10-05'),
(27, 7, 10, 1, '2025-10-10'),
(28, 8, 6, 1, '2025-10-15'),
(29, 9, 8, 1, '2025-10-20'),
(30, 10, 3, 3, '2025-10-25');

-- 1ra consulta
SELECT
    p.nombre AS producto,
    SUM(v.cantidad * p.precio) AS ingreso_total
FROM
    ventas v
JOIN
    productos p ON v.producto_id = p.id
GROUP BY
    p.nombre
ORDER BY
    ingreso_total DESC;

-- 2da consulta
SELECT
    c.nombre AS cliente,
    SUM(v.cantidad * p.precio) AS monto_total_gastado
FROM
    ventas v
JOIN
    clientes c ON v.cliente_id = c.id
JOIN
    productos p ON v.producto_id = p.id
GROUP BY
    c.nombre
ORDER BY
    monto_total_gastado DESC
LIMIT 5;

-- 3ra consulta
SELECT
    c.nombre AS cliente,
    -- Usamos CAST(AS NUMERIC) para asegurar la precisión decimal antes de redondear
    ROUND(CAST(SUM(v.cantidad * p.precio) AS NUMERIC) / COUNT(DISTINCT v.id), 2) AS ticket_promedio
FROM
    ventas v
JOIN
    clientes c ON v.cliente_id = c.id
JOIN
    productos p ON v.producto_id = p.id
GROUP BY
    c.nombre
ORDER BY
    ticket_promedio DESC;

-- 4ta consulta
WITH ProductosRankeados AS (
    SELECT
        p.categoria,
        p.nombre AS producto,
        SUM(v.cantidad) AS total_vendido,
        -- Asigna un número de fila dentro de cada categoría, ordenado por cantidad vendida
        ROW_NUMBER() OVER (PARTITION BY p.categoria ORDER BY SUM(v.cantidad) DESC) as rango
    FROM
        ventas v
    JOIN
        productos p ON v.producto_id = p.id
    GROUP BY
        p.categoria, p.nombre
)
SELECT
    categoria,
    producto,
    total_vendido
FROM
    ProductosRankeados
WHERE
    rango = 1; -- Selecciona solo el producto que quedó en la primera posición (el más vendido)

-- 5ta consulta
SELECT
    -- Trunca la fecha al inicio del mes para agrupar
    DATE_TRUNC('month', fecha) AS mes,
    SUM(v.cantidad * p.precio) AS ventas_mensuales
FROM
    ventas v
JOIN
    productos p ON v.producto_id = p.id
GROUP BY
    mes
ORDER BY
    mes;