#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script pour créer une présentation PowerPoint professionnelle sur AssetFlow
Thème: Bleu marine et mauve
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor

# Couleurs du thème
BLEU_MARINE = RGBColor(25, 42, 86)      # #192A56
MAUVE = RGBColor(136, 84, 208)          # #8854D0
MAUVE_CLAIR = RGBColor(165, 105, 189)   # #A569BD
BLANC = RGBColor(255, 255, 255)
GRIS_CLAIR = RGBColor(236, 240, 241)    # #ECF0F1
GRIS_FONCE = RGBColor(52, 73, 94)       # #34495E

def add_title_slide(prs, title, subtitle=""):
    """Ajoute une slide de titre"""
    slide_layout = prs.slide_layouts[6]  # Blank layout
    slide = prs.slides.add_slide(slide_layout)
    
    # Fond bleu marine
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = BLEU_MARINE
    
    # Titre principal
    left = Inches(0.5)
    top = Inches(2.5)
    width = Inches(9)
    height = Inches(1.5)
    
    title_box = slide.shapes.add_textbox(left, top, width, height)
    text_frame = title_box.text_frame
    text_frame.text = title
    
    paragraph = text_frame.paragraphs[0]
    paragraph.alignment = PP_ALIGN.CENTER
    paragraph.font.size = Pt(54)
    paragraph.font.bold = True
    paragraph.font.color.rgb = BLANC
    
    # Sous-titre si présent
    if subtitle:
        left = Inches(0.5)
        top = Inches(4.2)
        width = Inches(9)
        height = Inches(1)
        
        subtitle_box = slide.shapes.add_textbox(left, top, width, height)
        text_frame = subtitle_box.text_frame
        text_frame.text = subtitle
        
        paragraph = text_frame.paragraphs[0]
        paragraph.alignment = PP_ALIGN.CENTER
        paragraph.font.size = Pt(24)
        paragraph.font.color.rgb = MAUVE_CLAIR
    
    return slide

def add_content_slide(prs, title, content_items, slide_number):
    """Ajoute une slide de contenu avec puces"""
    slide_layout = prs.slide_layouts[6]  # Blank layout
    slide = prs.slides.add_slide(slide_layout)
    
    # Fond blanc
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = BLANC
    
    # Barre de titre en haut (bleu marine)
    left = Inches(0)
    top = Inches(0)
    width = Inches(10)
    height = Inches(1.2)
    
    title_shape = slide.shapes.add_shape(
        1,  # Rectangle
        left, top, width, height
    )
    title_shape.fill.solid()
    title_shape.fill.fore_color.rgb = BLEU_MARINE
    title_shape.line.color.rgb = BLEU_MARINE
    
    # Texte du titre
    text_frame = title_shape.text_frame
    text_frame.text = title
    text_frame.margin_left = Inches(0.3)
    text_frame.margin_top = Inches(0.2)
    
    paragraph = text_frame.paragraphs[0]
    paragraph.font.size = Pt(36)
    paragraph.font.bold = True
    paragraph.font.color.rgb = BLANC
    
    # Accent mauve sur le côté
    left = Inches(0)
    top = Inches(1.2)
    width = Inches(0.15)
    height = Inches(6.3)
    
    accent_shape = slide.shapes.add_shape(
        1,  # Rectangle
        left, top, width, height
    )
    accent_shape.fill.solid()
    accent_shape.fill.fore_color.rgb = MAUVE
    accent_shape.line.color.rgb = MAUVE
    
    # Contenu
    left = Inches(0.5)
    top = Inches(1.8)
    width = Inches(9)
    height = Inches(5)
    
    content_box = slide.shapes.add_textbox(left, top, width, height)
    text_frame = content_box.text_frame
    text_frame.word_wrap = True
    
    for i, item in enumerate(content_items):
        if i > 0:
            text_frame.add_paragraph()
        
        p = text_frame.paragraphs[i]
        p.text = item
        p.level = 0
        p.font.size = Pt(20)
        p.font.color.rgb = GRIS_FONCE
        p.space_before = Pt(12)
        p.space_after = Pt(12)
        
        # Puce personnalisée (cercle mauve)
        p.font.bold = False
    
    # Numéro de slide en bas à droite
    left = Inches(9)
    top = Inches(7)
    width = Inches(0.5)
    height = Inches(0.3)
    
    number_box = slide.shapes.add_textbox(left, top, width, height)
    text_frame = number_box.text_frame
    text_frame.text = str(slide_number)
    
    paragraph = text_frame.paragraphs[0]
    paragraph.alignment = PP_ALIGN.RIGHT
    paragraph.font.size = Pt(14)
    paragraph.font.color.rgb = GRIS_FONCE
    
    return slide

def add_principles_slide(prs, title, principles, slide_number):
    """Ajoute une slide avec des principes (avec icônes textuelles)"""
    slide_layout = prs.slide_layouts[6]  # Blank layout
    slide = prs.slides.add_slide(slide_layout)
    
    # Fond blanc
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = BLANC
    
    # Barre de titre en haut (bleu marine)
    left = Inches(0)
    top = Inches(0)
    width = Inches(10)
    height = Inches(1.2)
    
    title_shape = slide.shapes.add_shape(
        1,  # Rectangle
        left, top, width, height
    )
    title_shape.fill.solid()
    title_shape.fill.fore_color.rgb = BLEU_MARINE
    title_shape.line.color.rgb = BLEU_MARINE
    
    # Texte du titre
    text_frame = title_shape.text_frame
    text_frame.text = title
    text_frame.margin_left = Inches(0.3)
    text_frame.margin_top = Inches(0.2)
    
    paragraph = text_frame.paragraphs[0]
    paragraph.font.size = Pt(32)
    paragraph.font.bold = True
    paragraph.font.color.rgb = BLANC
    
    # Accent mauve sur le côté
    left = Inches(0)
    top = Inches(1.2)
    width = Inches(0.15)
    height = Inches(6.3)
    
    accent_shape = slide.shapes.add_shape(
        1,  # Rectangle
        left, top, width, height
    )
    accent_shape.fill.solid()
    accent_shape.fill.fore_color.rgb = MAUVE
    accent_shape.line.color.rgb = MAUVE
    
    # Principes en grille (2 colonnes)
    start_left = Inches(0.8)
    start_top = Inches(2)
    box_width = Inches(4)
    box_height = Inches(1.2)
    spacing_x = Inches(4.5)
    spacing_y = Inches(1.5)
    
    icons = ["✓", "🔒", "📋", "⚡", "📈"]
    
    for i, principle in enumerate(principles):
        row = i // 2
        col = i % 2
        
        left = start_left + (col * spacing_x)
        top = start_top + (row * spacing_y)
        
        # Boîte de principe
        principle_box = slide.shapes.add_textbox(left, top, box_width, box_height)
        text_frame = principle_box.text_frame
        text_frame.word_wrap = True
        
        # Icône
        p = text_frame.paragraphs[0]
        p.text = f"{icons[i] if i < len(icons) else '•'} {principle}"
        p.font.size = Pt(18)
        p.font.bold = True
        p.font.color.rgb = MAUVE
        p.space_after = Pt(6)
    
    # Numéro de slide en bas à droite
    left = Inches(9)
    top = Inches(7)
    width = Inches(0.5)
    height = Inches(0.3)
    
    number_box = slide.shapes.add_textbox(left, top, width, height)
    text_frame = number_box.text_frame
    text_frame.text = str(slide_number)
    
    paragraph = text_frame.paragraphs[0]
    paragraph.alignment = PP_ALIGN.RIGHT
    paragraph.font.size = Pt(14)
    paragraph.font.color.rgb = GRIS_FONCE
    
    return slide

def create_assetflow_presentation():
    """Crée la présentation complète AssetFlow"""
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Slide de titre
    add_title_slide(
        prs,
        "AssetFlow",
        "Solution de Gestion des Actifs IT"
    )
    
    # Slide 1: Problématique
    add_content_slide(
        prs,
        "Problématique",
        [
            "• La gestion des actifs IT est souvent manuelle et non centralisée",
            "• Les fichiers Excel entraînent un manque de traçabilité",
            "• Processus peu sécurisés et inefficaces",
            "• Difficulté à suivre le cycle de vie des équipements",
            "• Perte de temps pour les équipes IT"
        ],
        1
    )
    
    # Slide 2: Objectif du projet
    add_content_slide(
        prs,
        "Objectif du Projet",
        [
            "• Développer une solution numérique de gestion des actifs IT",
            "• Suivre le cycle de vie complet des équipements",
            "• Automatiser les statuts et les processus",
            "• Assurer la sécurité et la conformité des données",
            "• Améliorer l'efficacité opérationnelle de la DSI"
        ],
        2
    )
    
    # Slide 3: Description de la solution
    add_content_slide(
        prs,
        "Description de la Solution",
        [
            "• Plateforme web développée avec Laravel, PHP, MySQL",
            "• Interface moderne avec JavaScript, HTML et CSS",
            "• Gestion complète du cycle de vie des actifs",
            "• Traçabilité totale de toutes les opérations",
            "• Suivi des statuts : en stock, attribué, réparation, retiré",
            "• Génération de rapports dynamiques et tableaux de bord"
        ],
        3
    )
    
    # Slide 4: Respect des principes de Gouvernance du SI
    add_principles_slide(
        prs,
        "Respect des Principes de Gouvernance du SI",
        [
            "Traçabilité et transparence",
            "Sécurité des données",
            "Conformité et auditabilité",
            "Efficacité opérationnelle",
            "Amélioration continue"
        ],
        4
    )
    
    # Slide 5: Apports pour les utilisateurs et la DSI
    add_content_slide(
        prs,
        "Apports pour les Utilisateurs et la DSI",
        [
            "• Gain de temps significatif pour les techniciens IT",
            "• Meilleure visibilité pour les managers DSI",
            "• Réduction des coûts opérationnels",
            "• Amélioration de la sécurité et de la conformité",
            "• Prise de décision basée sur des données fiables",
            "• Optimisation de l'utilisation des ressources"
        ],
        5
    )
    
    # Sauvegarder la présentation
    filename = "AssetFlow_Presentation.pptx"
    prs.save(filename)
    print(f"✓ Présentation créée avec succès : {filename}")
    return filename

if __name__ == "__main__":
    create_assetflow_presentation()
