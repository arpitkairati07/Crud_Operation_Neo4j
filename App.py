from neo4j import GraphDatabase
URI="neo4j://127.0.0.1:7687"
USERNAME="neo4j"
PASSWORD="Arpit@1234"
driver = GraphDatabase.driver(URI,auth=(USERNAME,PASSWORD))


# Creating a Node

def create_user(name, email):
    with driver.session() as session:
        session.run(
            "CREATE (u:User {name: $name, email: $email})",
            name=name,
            email=email
        )
        print("User created")


# Building a Relationship
def create_relationship(name1, name2):
    with driver.session() as session:
        session.run(
            """
            MATCH (a:User {name: $name1}), (b:User {name: $name2})
            CREATE (a)-[:FRIEND]->(b)
            """,
            name1=name1,
            name2=name2
        )
        print("Relationship created")

# Reading a Node 

def get_connections():
    with driver.session() as session:
        result = session.run(
            """
            MATCH (a:User)-[:FRIEND]->(b:User)
            RETURN a.name, b.name
            """
        )

        for record in result:
            print(f"{record['a.name']} -> {record['b.name']}")

# Update

def update_user(old_name, new_name):
    with driver.session() as session:
        session.run(
            """
            MATCH (u:User {name: $old_name})
            SET u.name = $new_name
            """,
            old_name=old_name,
            new_name=new_name
        )
        print("User updated")


# DElete Operation

def delete_user(name):
    with driver.session() as session:
        session.run(
            """
            MATCH (u:User {name: $name})
            DETACH DELETE u
            """,
            name=name
        )
        print("User deleted")



if __name__ == "__main__":
    create_user("Arpit", "arpit@example.com")
    create_user("John", "john@example.com")

    create_relationship("Arpit", "John")

    print("\nUsers:")
    get_connections()


    update_user("Arpit", "Arpit Updated")

    delete_user("John")