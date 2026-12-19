-- Создание таблиц для импорта
CREATE TABLE users_import (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    role VARCHAR(50) NOT NULL,
    full_name VARCHAR(150) NOT NULL,
    login VARCHAR(150) NOT NULL UNIQUE,
    password TEXT NOT NULL
);

CREATE TABLE products_import (
    article VARCHAR(20) PRIMARY KEY,
    name VARCHAR(150) NOT NULL,
    unit VARCHAR(20),
    price NUMERIC(10, 2) NOT NULL,
    supplier VARCHAR(100),
    manufacturer VARCHAR(100),
    category VARCHAR(100),
    discount INTEGER DEFAULT 0,
    stock_quantity INTEGER DEFAULT 0,
    description TEXT,
    photo VARCHAR(100)
);

CREATE TABLE pickup_points_import (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    address TEXT NOT NULL
);

CREATE TABLE orders_import (
    id INTEGER PRIMARY KEY,
    products_text TEXT NOT NULL,
    order_date TEXT NOT NULL,
    delivery_date TEXT,
    pickup_point INTEGER NOT NULL,
    customer_name VARCHAR(150) NOT NULL,
    pickup_code INTEGER,
    status VARCHAR(50)
);

CREATE TABLE order_items_import (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    order_id INTEGER NOT NULL,
    product_article VARCHAR(20) NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0)
);

-- Заполнение таблиц

COPY products_import(
    article,
    name,
    unit,
    price,
    supplier,
    manufacturer,
    category,
    discount,
    stock_quantity,
    description,
    photo
)
FROM '/Users/admin/prog/demo_2026/docs/Products.csv'
WITH (
    FORMAT CSV,
    HEADER true,
    DELIMITER ';',
    ENCODING 'UTF8'
);

COPY users_import(
    role,
    full_name,
    login,
    password
)
FROM '/Users/admin/prog/demo_2026/docs/Users.csv'
WITH (
    FORMAT CSV,
    HEADER true,
    DELIMITER ';',
    ENCODING 'UTF8'
);

COPY orders_import(
    id,
    products_text,
    order_date,
    delivery_date,
    pickup_point,
    customer_name,
    pickup_code,
    status
)
FROM '/Users/admin/prog/demo_2026/docs/Orders.csv'
WITH (
    FORMAT CSV,
    HEADER true,
    DELIMITER ';',
    ENCODING 'UTF8'
);

COPY pickup_points_import(address)
FROM '/Users/admin/prog/demo_2026/docs/Pickup_points.csv'
WITH (
    FORMAT CSV,
    DELIMITER E'\t',
    ENCODING 'UTF8'
);

-- Удаление ;; из .csv

UPDATE pickup_points_import
SET address = rtrim(address, ';');

-- Создание итоговых таблиц

CREATE TABLE categories (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE suppliers (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE manufacturers (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE units (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(20) NOT NULL UNIQUE
);

-- Наполнение итоговых таблиц

INSERT INTO categories (name)
SELECT DISTINCT category
FROM products_import
WHERE category IS NOT NULL;

INSERT INTO suppliers (name)
SELECT DISTINCT supplier
FROM products_import
WHERE supplier IS NOT NULL;

INSERT INTO manufacturers (name)
SELECT DISTINCT manufacturer
FROM products_import
WHERE manufacturer IS NOT NULL;

INSERT INTO units (name)
SELECT DISTINCT unit
FROM products_import
WHERE unit IS NOT NULL;

-- Создание нормализованной таблицы products

CREATE TABLE products (
    article VARCHAR(20) PRIMARY KEY,
    name VARCHAR(150) NOT NULL,
    unit_id INTEGER REFERENCES units(id),
    price NUMERIC(10, 2) NOT NULL,
    supplier_id INTEGER REFERENCES suppliers(id),
    manufacturer_id INTEGER REFERENCES manufacturers(id),
    category_id INTEGER REFERENCES categories(id),
    discount INTEGER DEFAULT 0,
    stock_quantity INTEGER DEFAULT 0,
    description TEXT,
    photo VARCHAR(100)
);

-- Заполнение products товарами

INSERT INTO products (
    article,
    name,
    unit_id,
    price,
    supplier_id,
    manufacturer_id,
    category_id,
    discount,
    stock_quantity,
    description,
    photo
)
SELECT
    p.article,
    p.name,
    u.id,
    p.price,
    s.id,
    m.id,
    c.id,
    p.discount,
    p.stock_quantity,
    p.description,
    p.photo
FROM products_import p
JOIN units u
    ON p.unit = u.name
JOIN suppliers s
    ON p.supplier = s.name
JOIN manufacturers m
    ON p.manufacturer = m.name
JOIN categories c
    ON p.category = c.name;

-- Создание таблицы roles и ее заполнение

CREATE TABLE roles (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(50) NOT NULL UNIQUE
);

INSERT INTO roles (name)
SELECT DISTINCT role
FROM users_import
WHERE role IS NOT NULL;

-- Создание таблицы users и ее заполнение

CREATE TABLE users (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    role_id INTEGER NOT NULL REFERENCES roles(id),
    full_name VARCHAR(150) NOT NULL,
    login VARCHAR(150) NOT NULL UNIQUE,
    password TEXT NOT NULL
);

INSERT INTO users (
    role_id,
    full_name,
    login,
    password
)
SELECT
    r.id,
    u.full_name,
    u.login,
    u.password
FROM users_import u
JOIN roles r
    ON u.role = r.name;

-- Создание pickup_points и ее заполнение (отсюда)

CREATE TABLE pickup_points (
    id INTEGER PRIMARY KEY,
    address TEXT NOT NULL
);

INSERT INTO pickup_points (id, address)
SELECT id, address
FROM pickup_points_import
ORDER BY id;

-- orders

CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    order_date DATE NOT NULL,
    delivery_date DATE,
    pickup_point_id INTEGER NOT NULL REFERENCES pickup_points(id),
    user_id INTEGER NOT NULL REFERENCES users(id),
    pickup_code INTEGER,
    status VARCHAR(50)
);

INSERT INTO orders (
    id,
    order_date,
    delivery_date,
    pickup_point_id,
    user_id,
    pickup_code,
    status
)
SELECT
    o.id,
    to_date(o.order_date, 'MM/DD/YY'),
    to_date(o.delivery_date, 'MM/DD/YY'),
    pp.id,
    u.id,
    o.pickup_code,
    TRIM(o.status)
FROM orders_import o
JOIN pickup_points pp
    ON o.pickup_point = pp.id
JOIN users u
    ON o.customer_name = u.full_name
JOIN roles r
    ON u.role_id = r.id;
-- order_items

CREATE TABLE order_items (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    order_id INTEGER NOT NULL REFERENCES orders(id) ON DELETE CASCADE,
    product_article VARCHAR(20) NOT NULL REFERENCES products(article),
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    UNIQUE (order_id, product_article)
);

CREATE SEQUENCE orders_id_seq;

SELECT setval(
    'orders_id_seq',
    COALESCE((SELECT MAX(id) FROM orders), 0) + 1,
    false
);

ALTER TABLE orders
ALTER COLUMN id SET DEFAULT nextval('orders_id_seq');

ALTER SEQUENCE orders_id_seq
OWNED BY orders.id;