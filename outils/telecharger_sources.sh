#!/bin/bash
# Télécharge les sources qui ont une adresse stable. À lancer dans un dossier vide. Voir SOURCES.md pour les autres.
O=https://data.ofgl.fr/api/explore/v2.1/catalog/datasets; A=https://api-lannuaire.service-public.gouv.fr/api/explore/v2.1/catalog/datasets; E=https://data.education.gouv.fr/api/explore/v2.1/catalog/datasets
x(){ f=$1;u=$2;shift 2; [ -s $f ] && return; curl -s -G -m 3000 "$u" "$@" -o $f.p -w "$f %{http_code} %{size_download} %{time_total}s\n" && mv $f.p $f; }
x ofgl_com.parquet $O/donnees_carto_communes/exports/parquet --data-urlencode 'select=insee,agregat,type,m_2025,m_hab_2025' --data-urlencode 'where=agregat in ("Recettes de fonctionnement","Dépenses de fonctionnement","Epargne brute","Taux d'"'"'épargne brute","Encours de dette","Dotation globale de fonctionnement","Dépenses d'"'"'équipement","Frais de personnel","Capacité de désendettement")' &
x ofgl_gfp.parquet $O/donnees_carto_gfps/exports/parquet --data-urlencode 'select=siren,nom,agregat,type,m_2025,m_hab_2025' &
x fisc.parquet $O/base-fiscale-simplifiee/exports/parquet --data-urlencode 'where=exer="2025"' --data-urlencode 'select=insee_n,dispositif_fiscal,destinataire,taux_net,taux_vote,rural,montagne,touristique,optepci,ptot_n' &
wait
x compet.parquet $A/api-lannuaire-administration-locale-competence-geographique/exports/parquet --data-urlencode 'where=code_type_service_local in ("prefecture","sous_pref","cdg","tresorerie","gendarmerie","ddt","caue","adil","france_services","ad","ta","sip")' &
x annuaire.json $A/api-lannuaire-administration/exports/json --data-urlencode 'select=id,nom,siret,siren,adresse,telephone,adresse_courriel,site_internet,plage_ouverture,commentaire_plage_ouverture,pivot,code_insee_commune,date_modification,url_service_public,ancien_code_pivot' --data-urlencode 'where=categorie="SL"' &
x ecoles.json $E/fr-en-annuaire-education/exports/json --data-urlencode 'select=identifiant_de_l_etablissement,nom_etablissement,type_etablissement,statut_public_prive,code_commune,nombre_d_eleves,etat,ecole_maternelle,ecole_elementaire,restauration,adresse_1,rpi_concentre' &
wait
x fs.csv https://static.data.gouv.fr/resources/liste-des-structures-labellisees-france-services/31576dff-fd61-4de9-819f-32c2f880b142/20261221-190008/liste-fs-20261221.csv
x pvd.csv https://static.data.gouv.fr/resources/programme-petites-villes-de-demain/20260819-140115/liste-pvd-com2026-20260819.csv
x va.csv https://static.data.gouv.fr/resources/dispositif-villages-davenir/fbef04bb-3df9-4d6d-a23f-0a0034f6a3f8/20261221-155717/liste-va-com2026-20261221.csv
echo FINI
