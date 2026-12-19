import os

import psycopg
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL не найден в .env")


def import_order_items():
    with psycopg.connect(DATABASE_URL) as conn:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT id, products_text
                FROM orders_import
                ORDER BY id;
            """)

            orders = cursor.fetchall()

            for order_id, products_text in orders:
                values = [
                    value.strip()
                    for value in products_text.split(",")
                ]

                if len(values) % 2 != 0:
                    raise ValueError(
                        f"Некорректный состав заказа {order_id}"
                    )

                for i in range(0, len(values), 2):
                    article = values[i]
                    quantity = int(values[i + 1])

                    cursor.execute(
                        """
                        INSERT INTO order_items (
                            order_id,
                            product_article,
                            quantity
                        )
                        VALUES (%s, %s, %s);
                        """,
                        (order_id, article, quantity)
                    )

    print("Товары заказов успешно импортированы!")


if __name__ == "__main__":
    import_order_items()