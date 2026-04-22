"""Database seeder with test data for development."""

from app import create_app
from app.extensions import db
from app.models import User, Project, Application


def seed_database():
    """Populate the database with test users, projects, and applications."""
    app = create_app()

    with app.app_context():
        # Drop and recreate all tables
        db.drop_all()
        db.create_all()

        # --- Users ---
        teacher = User(
            email="teacher@univ.fr",
            first_name="Jean",
            last_name="Dupont",
            role="teacher",
        )
        teacher.set_password("teacher123")

        teacher2 = User(
            email="prof.martin@univ.fr",
            first_name="Marie",
            last_name="Martin",
            role="teacher",
        )
        teacher2.set_password("teacher123")

        student = User(
            email="student@univ.fr",
            first_name="Paul",
            last_name="Kamga",
            role="student",
        )
        student.set_password("student123")

        student2 = User(
            email="alice.ngo@univ.fr",
            first_name="Alice",
            last_name="Ngo",
            role="student",
        )
        student2.set_password("student123")

        student3 = User(
            email="bruno.fotso@univ.fr",
            first_name="Bruno",
            last_name="Fotso",
            role="student",
        )
        student3.set_password("student123")

        admin = User(
            email="admin@univ.fr",
            first_name="Admin",
            last_name="Système",
            role="admin",
        )
        admin.set_password("admin123")

        db.session.add_all([teacher, teacher2, student, student2, student3, admin])
        db.session.commit()

        # --- Projects ---
        projects_data = [
            {
                "title": "Application Web de Gestion de Bibliothèque",
                "description": (
                    "Concevoir et développer une application web complète "
                    "pour la gestion d'une bibliothèque universitaire. "
                    "Le système doit permettre la gestion du catalogue de livres, "
                    "les emprunts et retours, la gestion des adhérents, "
                    "et la génération de rapports statistiques.\n\n"
                    "Technologies requises : Python (Flask/Django), "
                    "Base de données SQL, HTML/CSS/JavaScript.\n\n"
                    "Livrables attendus : Code source, documentation technique, "
                    "et rapport de projet."
                ),
                "teacher_id": teacher.id,
                "max_students": 3,
                "status": "open",
            },
            {
                "title": "Système de Reconnaissance Faciale pour le Contrôle d'Accès",
                "description": (
                    "Développer un prototype de système de reconnaissance faciale "
                    "pour automatiser le contrôle d'accès aux salles de cours. "
                    "Le projet implique l'utilisation de techniques d'apprentissage "
                    "automatique et de vision par ordinateur.\n\n"
                    "Technologies : Python, OpenCV, TensorFlow/PyTorch.\n\n"
                    "Prérequis : Connaissances en machine learning et traitement d'images."
                ),
                "teacher_id": teacher.id,
                "max_students": 2,
                "status": "open",
            },
            {
                "title": "Plateforme E-commerce pour Artisans Locaux",
                "description": (
                    "Créer une plateforme de vente en ligne destinée aux artisans "
                    "locaux de la région du Littoral. La plateforme doit inclure "
                    "un catalogue produits, un système de panier, "
                    "un module de paiement simulé, et un tableau de bord vendeur.\n\n"
                    "Technologies : Framework web au choix, base de données relationnelle, "
                    "API RESTful."
                ),
                "teacher_id": teacher2.id,
                "max_students": 4,
                "status": "open",
            },
            {
                "title": "Application Mobile de Suivi des Notes Étudiantes",
                "description": (
                    "Développer une application mobile multiplateforme permettant "
                    "aux étudiants de consulter leurs notes, emplois du temps, "
                    "et informations académiques en temps réel.\n\n"
                    "Technologies : Flutter ou React Native, API backend, "
                    "base de données.\n\n"
                    "Le projet inclut la conception UX/UI, le développement "
                    "et les tests utilisateurs."
                ),
                "teacher_id": teacher2.id,
                "max_students": 3,
                "status": "open",
            },
            {
                "title": "Analyse de Données Climatiques du Cameroun",
                "description": (
                    "Collecter, analyser et visualiser les données climatiques "
                    "historiques du Cameroun afin d'identifier des tendances "
                    "et des patterns significatifs liés au changement climatique.\n\n"
                    "Technologies : Python, Pandas, Matplotlib/Plotly, Jupyter Notebooks.\n\n"
                    "Livrables : Notebooks d'analyse, rapport de conclusions, "
                    "dashboard interactif."
                ),
                "teacher_id": teacher.id,
                "max_students": 2,
                "status": "closed",
            },
            {
                "title": "Chatbot Intelligent pour l'Orientation Universitaire",
                "description": (
                    "Concevoir un chatbot capable de répondre aux questions "
                    "des futurs étudiants sur les filières, conditions d'admission, "
                    "et vie universitaire à l'Université de Douala.\n\n"
                    "Technologies : Python, NLP (spaCy ou Transformers), Flask API.\n\n"
                    "Le chatbot doit supporter le français et l'anglais."
                ),
                "teacher_id": teacher2.id,
                "max_students": 2,
                "status": "completed",
            },
        ]

        project_objects = []
        for data in projects_data:
            project = Project(**data)
            project_objects.append(project)
            db.session.add(project)

        db.session.commit()

        # --- Applications ---
        applications_data = [
            {
                "student_id": student.id,
                "project_id": project_objects[0].id,
                "motivation": (
                    "Je suis très intéressé par le développement web et j'ai "
                    "déjà réalisé plusieurs projets personnels avec Flask. "
                    "Ce projet de gestion de bibliothèque me permettrait "
                    "d'approfondir mes compétences en bases de données "
                    "et en architecture logicielle. J'ai également une "
                    "expérience avec les API RESTful et le déploiement "
                    "d'applications web."
                ),
                "status": "accepted",
            },
            {
                "student_id": student2.id,
                "project_id": project_objects[0].id,
                "motivation": (
                    "Passionnée par la programmation et les systèmes "
                    "d'information, je souhaite rejoindre ce projet pour "
                    "mettre en pratique mes connaissances théoriques. "
                    "J'ai suivi des cours en ligne sur le développement "
                    "full-stack et je maîtrise Python, HTML/CSS et SQL. "
                    "Ce projet serait une excellente opportunité d'apprentissage."
                ),
                "status": "pending",
            },
            {
                "student_id": student.id,
                "project_id": project_objects[2].id,
                "motivation": (
                    "Le commerce en ligne est un domaine qui me passionne "
                    "et j'aimerais contribuer à la création d'une plateforme "
                    "utile pour les artisans locaux. J'ai des compétences "
                    "en développement web et en design d'interface utilisateur. "
                    "Je suis motivé et prêt à m'investir pleinement dans ce projet."
                ),
                "status": "pending",
            },
            {
                "student_id": student3.id,
                "project_id": project_objects[1].id,
                "motivation": (
                    "La vision par ordinateur et l'intelligence artificielle "
                    "sont des domaines qui m'intéressent énormément. J'ai "
                    "déjà travaillé avec OpenCV dans le cadre d'un projet "
                    "personnel de détection d'objets. Ce projet de reconnaissance "
                    "faciale serait l'occasion idéale d'approfondir mes "
                    "compétences en deep learning et en traitement d'images."
                ),
                "status": "pending",
            },
            {
                "student_id": student2.id,
                "project_id": project_objects[3].id,
                "motivation": (
                    "J'ai une grande passion pour le développement mobile "
                    "et j'ai déjà réalisé deux petites applications avec "
                    "Flutter. Ce projet me permettrait de travailler sur "
                    "une application à impact réel pour les étudiants. "
                    "Je suis organisée, méthodique et j'ai l'habitude "
                    "de travailler en équipe."
                ),
                "status": "accepted",
            },
        ]

        for data in applications_data:
            application = Application(**data)
            db.session.add(application)

        db.session.commit()
        print("Database seeded successfully!")
        print("Test credentials:")
        print("  Teacher: teacher@univ.fr / teacher123")
        print("  Student: student@univ.fr / student123")
        print("  Admin:   admin@univ.fr   / admin123")


if __name__ == "__main__":
    seed_database()
