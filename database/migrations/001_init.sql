-- Ingredientes de prueba
INSERT INTO ingredientes (nombre, cantidad, costo_unitario) VALUES
('Manzana', 20, 0.5),
('Harina', 50, 0.2),
('Azúcar', 30, 0.3),
('Mantequilla', 10, 0.8);

-- Postres de prueba
INSERT INTO postres (nombre, descripcion, cantidad, precio) VALUES
('Pie de Manzana', 'Un clásico pie con manzanas frescas', 5, 6.5),
('Galletas de Azúcar', 'Crujientes galletas dulces', 10, 1.2);

-- Relación postre-ingredientes (ejemplo Pie de Manzana usa 3 manzanas, 2 harina, 1 azúcar, 1 mantequilla por unidad)
INSERT INTO postre_ingredientes (postre_id, ingrediente_id, cantidad_usada) VALUES
(1, 1, 3), -- Pie usa 3 manzanas
(1, 2, 2), -- Pie usa 2 harina
(1, 3, 1), -- Pie usa 1 azúcar
(1, 4, 1), -- Pie usa 1 mantequilla

-- Galletas de Azúcar usa 1 harina y 1 azúcar por unidad
(2, 2, 1),
(2, 3, 1);
