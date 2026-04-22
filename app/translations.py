"""Bilingual translation system (French/English) with session-based switching."""

TRANSLATIONS = {
    # Navigation
    "nav_home": {"fr": "Accueil", "en": "Home"},
    "nav_projects": {"fr": "Projets", "en": "Projects"},
    "nav_dashboard": {"fr": "Tableau de bord", "en": "Dashboard"},
    "nav_my_applications": {"fr": "Mes candidatures", "en": "My Applications"},
    "nav_login": {"fr": "Connexion", "en": "Login"},
    "nav_register": {"fr": "Inscription", "en": "Register"},
    "nav_logout": {"fr": "Déconnexion", "en": "Logout"},

    # Auth
    "login_title": {"fr": "Connexion", "en": "Login"},
    "register_title": {"fr": "Inscription", "en": "Registration"},
    "email_label": {"fr": "Adresse email", "en": "Email Address"},
    "password_label": {"fr": "Mot de passe", "en": "Password"},
    "confirm_password_label": {"fr": "Confirmer le mot de passe", "en": "Confirm Password"},
    "first_name_label": {"fr": "Prénom", "en": "First Name"},
    "last_name_label": {"fr": "Nom", "en": "Last Name"},
    "role_label": {"fr": "Rôle", "en": "Role"},
    "role_student": {"fr": "Étudiant", "en": "Student"},
    "role_teacher": {"fr": "Enseignant", "en": "Teacher"},
    "btn_login": {"fr": "Se connecter", "en": "Log In"},
    "btn_register": {"fr": "S'inscrire", "en": "Sign Up"},
    "no_account": {"fr": "Pas encore de compte ?", "en": "Don't have an account?"},
    "have_account": {"fr": "Déjà un compte ?", "en": "Already have an account?"},
    "login_success": {"fr": "Connexion réussie !", "en": "Login successful!"},
    "logout_success": {"fr": "Vous êtes déconnecté.", "en": "You have been logged out."},
    "register_success": {"fr": "Compte créé avec succès !", "en": "Account created successfully!"},
    "invalid_credentials": {"fr": "Email ou mot de passe incorrect.", "en": "Invalid email or password."},
    "email_exists": {"fr": "Cet email est déjà utilisé.", "en": "This email is already in use."},

    # Landing page
    "hero_title": {"fr": "Plateforme de Gestion des Projets", "en": "Project Management Platform"},
    "hero_subtitle": {
        "fr": "Université de Douala — Connecter enseignants et étudiants autour de projets académiques",
        "en": "University of Douala — Connecting teachers and students around academic projects"
    },
    "hero_cta": {"fr": "Explorer les projets", "en": "Explore Projects"},
    "hero_register": {"fr": "Créer un compte", "en": "Create an Account"},
    "feature_submit_title": {"fr": "Soumettre des Projets", "en": "Submit Projects"},
    "feature_submit_desc": {
        "fr": "Les enseignants proposent des sujets de projets avec des descriptions détaillées.",
        "en": "Teachers propose project topics with detailed descriptions."
    },
    "feature_apply_title": {"fr": "Candidater", "en": "Apply"},
    "feature_apply_desc": {
        "fr": "Les étudiants soumettent leur motivation pour rejoindre un projet.",
        "en": "Students submit their motivation to join a project."
    },
    "feature_manage_title": {"fr": "Gérer & Suivre", "en": "Manage & Track"},
    "feature_manage_desc": {
        "fr": "Acceptez ou refusez les candidatures et suivez l'avancement.",
        "en": "Accept or reject applications and track progress."
    },

    # Dashboard
    "dashboard_title": {"fr": "Tableau de Bord", "en": "Dashboard"},
    "welcome_back": {"fr": "Bienvenue", "en": "Welcome"},
    "stat_my_projects": {"fr": "Mes Projets", "en": "My Projects"},
    "stat_total_applications": {"fr": "Candidatures Reçues", "en": "Applications Received"},
    "stat_accepted": {"fr": "Acceptées", "en": "Accepted"},
    "stat_pending": {"fr": "En attente", "en": "Pending"},
    "stat_rejected": {"fr": "Refusées", "en": "Rejected"},
    "stat_sent_applications": {"fr": "Candidatures Envoyées", "en": "Applications Sent"},
    "stat_available_projects": {"fr": "Projets Disponibles", "en": "Available Projects"},
    "recent_applications": {"fr": "Candidatures Récentes", "en": "Recent Applications"},
    "quick_actions": {"fr": "Actions Rapides", "en": "Quick Actions"},
    "create_new_project": {"fr": "Créer un nouveau projet", "en": "Create New Project"},
    "view_all_projects": {"fr": "Voir tous les projets", "en": "View All Projects"},
    "browse_projects": {"fr": "Parcourir les projets", "en": "Browse Projects"},
    "no_recent_applications": {"fr": "Aucune candidature récente.", "en": "No recent applications."},

    # Projects
    "projects_title": {"fr": "Projets Disponibles", "en": "Available Projects"},
    "project_detail": {"fr": "Détails du Projet", "en": "Project Details"},
    "search_placeholder": {"fr": "Rechercher un projet...", "en": "Search for a project..."},
    "filter_all": {"fr": "Tous", "en": "All"},
    "filter_open": {"fr": "Ouverts", "en": "Open"},
    "filter_closed": {"fr": "Fermés", "en": "Closed"},
    "filter_completed": {"fr": "Terminés", "en": "Completed"},
    "btn_search": {"fr": "Rechercher", "en": "Search"},
    "status_open": {"fr": "Ouvert", "en": "Open"},
    "status_closed": {"fr": "Fermé", "en": "Closed"},
    "status_completed": {"fr": "Terminé", "en": "Completed"},
    "max_students": {"fr": "Places max", "en": "Max Students"},
    "spots_remaining": {"fr": "Places restantes", "en": "Spots Remaining"},
    "posted_by": {"fr": "Proposé par", "en": "Posted by"},
    "posted_on": {"fr": "Publié le", "en": "Posted on"},
    "btn_view": {"fr": "Voir", "en": "View"},
    "btn_apply": {"fr": "Candidater", "en": "Apply"},
    "btn_edit": {"fr": "Modifier", "en": "Edit"},
    "btn_delete": {"fr": "Supprimer", "en": "Delete"},
    "btn_close_project": {"fr": "Clôturer", "en": "Close"},
    "btn_save": {"fr": "Enregistrer", "en": "Save"},
    "btn_cancel": {"fr": "Annuler", "en": "Cancel"},
    "btn_create": {"fr": "Créer", "en": "Create"},
    "btn_back": {"fr": "Retour", "en": "Back"},
    "create_project_title": {"fr": "Créer un Projet", "en": "Create a Project"},
    "edit_project_title": {"fr": "Modifier le Projet", "en": "Edit Project"},
    "project_title_label": {"fr": "Titre du projet", "en": "Project Title"},
    "project_desc_label": {"fr": "Description", "en": "Description"},
    "project_max_label": {"fr": "Nombre maximum d'étudiants", "en": "Maximum Number of Students"},
    "project_created": {"fr": "Projet créé avec succès !", "en": "Project created successfully!"},
    "project_updated": {"fr": "Projet mis à jour !", "en": "Project updated!"},
    "project_deleted": {"fr": "Projet supprimé.", "en": "Project deleted."},
    "project_closed": {"fr": "Projet clôturé.", "en": "Project closed."},
    "no_projects_found": {"fr": "Aucun projet trouvé.", "en": "No projects found."},
    "candidates": {"fr": "Candidats", "en": "Candidates"},
    "view_candidates": {"fr": "Voir les candidats", "en": "View Candidates"},
    "applications_count": {"fr": "Candidatures", "en": "Applications"},
    "pagination_prev": {"fr": "Précédent", "en": "Previous"},
    "pagination_next": {"fr": "Suivant", "en": "Next"},

    # Applications
    "apply_title": {"fr": "Candidater au Projet", "en": "Apply to Project"},
    "motivation_label": {"fr": "Lettre de motivation", "en": "Motivation Letter"},
    "motivation_placeholder": {
        "fr": "Expliquez pourquoi vous souhaitez rejoindre ce projet...",
        "en": "Explain why you want to join this project..."
    },
    "btn_submit_application": {"fr": "Envoyer ma candidature", "en": "Submit Application"},
    "application_sent": {"fr": "Candidature envoyée avec succès !", "en": "Application submitted successfully!"},
    "already_applied": {"fr": "Vous avez déjà candidaté à ce projet.", "en": "You have already applied to this project."},
    "project_not_open": {"fr": "Ce projet n'accepte plus de candidatures.", "en": "This project is no longer accepting applications."},
    "application_accepted": {
        "fr": "Candidature acceptée ! Un email de confirmation a été envoyé.",
        "en": "Application accepted! A confirmation email has been sent."
    },
    "application_rejected": {
        "fr": "Candidature refusée. L'étudiant a été notifié.",
        "en": "Application rejected. The student has been notified."
    },
    "my_applications_title": {"fr": "Mes Candidatures", "en": "My Applications"},
    "manage_candidates_title": {"fr": "Gérer les Candidats", "en": "Manage Candidates"},
    "no_applications": {"fr": "Aucune candidature.", "en": "No applications."},
    "btn_accept": {"fr": "Accepter", "en": "Accept"},
    "btn_reject": {"fr": "Refuser", "en": "Reject"},
    "status_pending": {"fr": "En attente", "en": "Pending"},
    "status_accepted": {"fr": "Acceptée", "en": "Accepted"},
    "status_rejected": {"fr": "Refusée", "en": "Rejected"},
    "student_name": {"fr": "Nom de l'étudiant", "en": "Student Name"},
    "applied_on": {"fr": "Candidaté le", "en": "Applied on"},

    # Admin
    "nav_admin": {"fr": "Administration", "en": "Administration"},
    "admin_dashboard_title": {"fr": "Administration", "en": "Administration"},
    "role_admin": {"fr": "Administrateur", "en": "Administrator"},
    "stat_total_users": {"fr": "Utilisateurs", "en": "Users"},
    "stat_total_projects": {"fr": "Total Projets", "en": "Total Projects"},
    "stat_total_applications_all": {"fr": "Total Candidatures", "en": "Total Applications"},
    "stat_teachers": {"fr": "Enseignants", "en": "Teachers"},
    "stat_students": {"fr": "Étudiants", "en": "Students"},
    "admin_users_title": {"fr": "Gestion des Utilisateurs", "en": "User Management"},
    "admin_projects_title": {"fr": "Gestion des Projets", "en": "Project Management"},
    "admin_all_applications": {"fr": "Toutes les Candidatures", "en": "All Applications"},
    "user_email": {"fr": "Email", "en": "Email"},
    "user_role": {"fr": "Rôle", "en": "Role"},
    "user_created": {"fr": "Inscrit le", "en": "Registered on"},
    "btn_change_role": {"fr": "Changer le rôle", "en": "Change Role"},
    "btn_deactivate": {"fr": "Désactiver", "en": "Deactivate"},
    "btn_activate": {"fr": "Activer", "en": "Activate"},
    "role_updated": {"fr": "Rôle mis à jour avec succès.", "en": "Role updated successfully."},
    "user_deactivated": {"fr": "Utilisateur désactivé.", "en": "User deactivated."},
    "user_activated": {"fr": "Utilisateur activé.", "en": "User activated."},
    "admin_view_users": {"fr": "Voir les utilisateurs", "en": "View Users"},
    "admin_view_projects": {"fr": "Voir les projets", "en": "View Projects"},
    "admin_overview": {"fr": "Vue d'ensemble", "en": "Overview"},
    "account_status": {"fr": "Statut du compte", "en": "Account Status"},
    "status_active": {"fr": "Actif", "en": "Active"},
    "status_inactive": {"fr": "Inactif", "en": "Inactive"},
    "admin_delete_project": {"fr": "Projet supprimé par l'administrateur.", "en": "Project deleted by administrator."},

    # General
    "university_name": {"fr": "Université de Douala", "en": "University of Douala"},
    "platform_name": {"fr": "ProjetUniD", "en": "ProjetUniD"},
    "footer_text": {
        "fr": "© 2024 Université de Douala — Plateforme de Gestion des Projets Académiques",
        "en": "© 2024 University of Douala — Academic Project Management Platform"
    },
    "access_denied": {"fr": "Accès refusé.", "en": "Access denied."},
    "not_found": {"fr": "Page non trouvée.", "en": "Page not found."},
    "confirm_delete": {"fr": "Êtes-vous sûr de vouloir supprimer ?", "en": "Are you sure you want to delete?"},
    "project_full": {"fr": "Ce projet est complet.", "en": "This project is full."},
}


def get_text(key, lang="fr"):
    """Get a translated string by key and language code."""
    entry = TRANSLATIONS.get(key, {})
    return entry.get(lang, entry.get("fr", key))
