# Le CIDOC CRM et ses extensions

## CIDOC CRM - Base

Le CIDOC CRM (*Conceptual Reference Model*) est le modèle conceptuel de référence du patrimoine culturel. Développé par le CIDOC de l'ICOM pour relier des descriptions hétérogènes sans en imposer aucune, il est publié sous le numéro ISO 21127:2023 et maintenu par le CIDOC CRM Special Interest Group (SIG)[^onto-crm]. Toutes les extensions s'y ancrent : c'est la couche de base du pont.

**L'événement est le pivot.** L'événement (**E5**) relie des personnes, des lieux, des objets et des documents dans un temps donné : une réunion publique, la signature d'un arrêté, le passage d'une crue s'y décrivent comme des nœuds datés et situés, auxquels le reste du graphe s'accroche. Une controverse territoriale, qui se déploie en événements, s'y saisit directement.

**Toute affirmation est un acte enregistré.** Pour saisir non seulement ce qui arrive, mais ce que les acteurs en disent, le CRM fournit la classe **E13** (*Attribute Assignment*) : attribuer une propriété à une chose devient un acte, avec son auteur (P14) et son moment (P4). La spécification précise que le mainteneur de la base est, en général, **neutre quant à la validité** de l'assertion enregistrée : il enregistre l'opinion d'autrui et la manière dont elle est advenue. Plusieurs E13 peuvent porter des valeurs contradictoires sur un même objet : le modèle est conçu pour la controverse, il ne l'arbitre pas.

## CIDOC CRM - Extensions

Les extensions du CRM partagent une même architecture : elles ajoutent des classes et des propriétés préfixées (S et O pour CRMsci, I et J pour CRMinf, SP et Q pour CRMgeo, D et L pour CRMdig), et **déclarent elles-mêmes** leurs ancrages sur le CRM de base, chaque classe d'extension étant une sous-classe d'une classe CRM, chaque propriété d'extension une sous-propriété d'une propriété CRM. Le pont ne fait que reprendre ces liens, tous issus des spécifications.

### CRMsci : l'observation scientifique

CRMsci 3.2 (mai 2026, références CRM 7.1.3 et CRMinf 1.2.1)[^onto-crmsci] modélise le raisonnement scientifique au sens de l'observation mesurée du monde. Sa classe centrale est **S4 *Single Observation*** (⊑ E13 : observer, c'est déjà attribuer) ; **S15 *Observable Entity*** (⊑ E1) définit ce qui peut être observé, si bien que tout E5 Event est, par généralisation inverse officielle, une entité observable ; **S21 *Measurement*** (⊑ E7) saisit l'acte de mesurer. Les propriétés O spécialisent les P de la base : O8 *observed* ⊑ P140, O9 *observed property type* ⊑ P177, O16 *observed value* ⊑ P141, O19 *encountered object* ⊑ P12, O31 *has validity time-span* ⊑ P4.

Pour le dispositif, CRMsci outille la saisie des mesures du territoire (crues, températures, débits, emprises observées) comme des actes datés portant sur des entités identifiables, donc critiquables et traçables au même titre que toute autre assertion du graphe.

### CRMinf : l'argumentation et les croyances

CRMinf 1.2.1 (avril 2026, références CRM 7.1.3 et CRMsci 3.2)[^onto-crminf] modélise la chaîne de l'argumentation : qui conclut quoi, à partir de quelles prémisses, en s'appuyant sur quelles preuves. Ses classes principales :

- **I1 *Argumentation*** (⊑ E7) : l'acte d'argumenter, dont toute attribution E13 est un cas par généralisation inverse officielle ;
- **I2 *Belief*** (⊑ E2) : la croyance d'un acteur, reliée par J4 *that* à sa proposition et par J5 *holds to be* à sa valeur (vrai ou faux) ;
- **I4 *Proposition Set*** et **I17 *One-Proposition Set*** (⊑ E89) : le contenu propositionnel ;
- **I7 *Belief Adoption*** (⊑ E7 via I1) : l'adoption de croyance, par laquelle un acteur (E39) adopte comme vraies des propositions tirées de l'interprétation d'un objet informationnel (E73) ; les exemples types de la spécification sont la citation académique, la réutilisation d'un jeu de données et la communication personnelle.

Les propriétés J spécialisent les P : J1 *used as premise* ⊑ P17, J2 *concluded that* ⊑ les relations temporelles P175/P185, J7 *is based on evidence from* ⊑ P16 (le lien à la preuve), J18 *assumed provenance* ⊑ P17, J20 *is about the provenance of* ⊑ P129.

!!! info "La valeur de croyance (I6) : un contournement documenté"

    La spécification CRMinf 1.2.1 ne donne pas d'IRI à la classe I6 *Belief Value* (la mention « URI: - » figure dans la spécification, et la classe est absente du RDFS). La propriété J5, qui l'aurait prise pour range, est donc inutilisable en l'état. Le dispositif contourne ce vide en typant la valeur par `P2 has type` vers un `E55 Type` d'un thesaurus local (par exemple ConfianceHaute, Incertain, Nié) directement sur le nœud I2 Belief. La spécification CRMinf utilise elle-même ce pattern de repli (P2 sur I7), et la migration vers J5 restera triviale le jour où I6 obtiendra une IRI officielle.

### CRMgeo : la spatiotemporalité

CRMgeo 2.0.1 (mai 2026, compatible CRM 7.1.3, GeoSPARQL 1.1 et WGS84 1.22)[^onto-crmgeo] introduit la distinction fondatrice entre le monde phénoménal et sa saisie déclarative :

- **SP1 *Phenomenal Spacetime Volume*** (⊑ E92) et **SP2 *Phenomenal Place*** (⊑ E53) : l'étendue réelle qu'une chose a occupée, sur terre et dans le temps (une crue a couvert telle surface entre telles dates) ;
- **SP3 *Reference Space*** (⊑ E1, via SP4 ⊑ E29) : un espace de référence (un cadre de coordonnées) ;
- **SP6 *Declarative Place*** (⊑ E53 et, par double ancrage officiel, sous `geosparql:Geometry`) et **SP7 *Declarative Spacetime Volume*** : la géométrie déclarative, c'est-à-dire la saisie chiffrée de cette étendue (un polygone dans un SIG) ;
- les propriétés Q relient les deux mondes : **Q4 *has spatial projection*** (la projection spatiale du volume spatiotemporel), **Q11 *approximates place***, et la généralisation inverse officielle par laquelle un point WGS84 est un SP6 *Declarative Place*.

CRMgeo importe lui-même GeoSPARQL 1.1 et WGS84 1.22 : les géométries déclaratives du graphe vivent donc dans le vocabulaire standard de l'Open Geospatial Consortium, et les périmètres du territoire (SCoT, zones d'étude) s'interrogent dans les mêmes requêtes que le reste du graphe.

### CRMdig : les objets et processus numériques

CRMdig 5.0 (octobre 2025, compatible CRM 7.1.3 et CRMsci 3.2)[^onto-crmdig] modélise le monde numérique du dispositif :

- **D1 *Digital Object*** (⊑ E73) : l'objet numérique, fichier ou donnée ;
- **D3 *Formal Derivation*** (⊑ E7) : la dérivation formelle, c'est-à-dire un calcul reproductible qui produit un objet à partir d'autres (une transformation, une exportation, une visualisation générée) ;
- **D7 *Digital Machine Event*** (⊑ E11 et E65, double ancrage officiel) : tout événement advenu sur machine ;
- **D10 *Software Execution***, **D11 *Digital Measurement Event*** (⊑ S21 *Measurement* de CRMsci), **D12 *Data Transfer Event*** ; **D8 *Digital Device***, **D13 *Digital Information Carrier***, **D14 *Software*** ; **D29 *Annotation Object*** / **D30 *Annotation Event*** pour l'annotation humaine, et **D35 *Area*** (la zone délimitée dans une image).

Les propriétés L spécialisent les P : L11 *had output* ⊑ P94 (ce que le processus a créé), L10 *had input* ⊑ P16, L23 *used software or firmware* ⊑ P16, L19 *stores* ⊑ P128 (ce qu'un support porte), L43 *annotates* ⊑ P129.

Pour le dispositif, CRMdig donne la traçabilité numérique complète : le fichier importé, le logiciel qui l'a traité, la dérivation qui a produit une carte ou une visualisation, l'annotation posée par l'enquêteur sont des événements et des objets du graphe, soumis au même régime que le reste (signés, sourcés, critiquables). Le numérique du dispositif est dans le graphe, pas à côté.

[^onto-crm]: Crofts, N., Doerr, M., Gill, T., Stead, S., & Stiff, M. (eds.) (2023). *Definition of the CIDOC Conceptual Reference Model*. CIDOC CRM Special Interest Group, ISO 21127:2023. [cidoc-crm.org](https://cidoc-crm.org/html/cidoc_crm_v7.1.3.html)

[^onto-crmsci]: *CRMsci: Scientific Observation Model*. Extension du CIDOC CRM, version 3.2 (mai 2026). [cidoc-crm.org/crmsci](https://cidoc-crm.org/extensions/crmsci/html/CRMsci_v3.2.html)

[^onto-crminf]: *CRMinf: The Argumentation Model*. Extension du CIDOC CRM, version 1.2.1 (avril 2026). [cidoc-crm.org/crminf](https://cidoc-crm.org/extensions/crminf/html/CRMinf_v1.2.1.html)

[^onto-crmgeo]: *CRMgeo: A Geographical Extension*. Extension du CIDOC CRM, version 2.0.1 (mai 2026). [cidoc-crm.org/crmgeo](https://cidoc-crm.org/extensions/crmgeo/html/CRMgeo_v2.0.1.html)

[^onto-crmdig]: *CRMdig: A CRM Extension for Integration of Digital Provenance Metadata*. Extension du CIDOC CRM, version 5.0 (octobre 2025). [cidoc-crm.org/crmdig](https://cidoc-crm.org/extensions/crmdig/html/CRMdig_v5.0.html)
