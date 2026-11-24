
from sqlalchemy import text
from database import SessionLocal


def migrate():
    with SessionLocal() as db:

        # Add NGO ownership to existing inventory
        db.execute(text("""
            ALTER TABLE inventory_items
            ADD COLUMN IF NOT EXISTS user_id INTEGER;
        """))

        db.execute(text("""
            DO $$
            BEGIN
                IF NOT EXISTS (
                    SELECT 1 FROM pg_constraint
                    WHERE conname = 'fk_inventory_items_user_id'
                ) THEN
                    ALTER TABLE inventory_items
                    ADD CONSTRAINT fk_inventory_items_user_id
                    FOREIGN KEY (user_id) REFERENCES users(id);
                END IF;
            END $$;
        """))

        # Remove old global uniqueness on item
        db.execute(text("""
            ALTER TABLE inventory_items
            DROP CONSTRAINT IF EXISTS inventory_items_item_key;
        """))

        # Each NGO can have its own record for the same resource
        db.execute(text("""
            CREATE UNIQUE INDEX IF NOT EXISTS
            uq_inventory_user_item
            ON inventory_items(user_id, item)
            WHERE user_id IS NOT NULL;
        """))

        # Resource request ownership
        for column in (
            "requester_id",
            "supplier_id",
            "reviewed_by",
        ):
            db.execute(text(f"""
                ALTER TABLE resource_requests
                ADD COLUMN IF NOT EXISTS {column} INTEGER;
            """))

            constraint = f"fk_resource_requests_{column}"

            db.execute(text(f"""
                DO $$
                BEGIN
                    IF NOT EXISTS (
                        SELECT 1 FROM pg_constraint
                        WHERE conname = '{constraint}'
                    ) THEN
                        ALTER TABLE resource_requests
                        ADD CONSTRAINT {constraint}
                        FOREIGN KEY ({column}) REFERENCES users(id);
                    END IF;
                END $$;
            """))

        db.execute(text("""
            ALTER TABLE resource_requests
            ADD COLUMN IF NOT EXISTS status
            VARCHAR(30) NOT NULL DEFAULT 'Pending';
        """))

        db.commit()

    print("Multi-NGO database migration completed successfully.")


if __name__ == "__main__":
    migrate()
