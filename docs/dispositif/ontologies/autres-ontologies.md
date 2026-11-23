# Autres ontologies : les standards externes

Trois standards externes complètent la pile : ils ne sont pas importés pour eux-mêmes, mais parce que le CIDOC CRM et ses extensions s'en servent. Chacun est importé par un modèle de la pile (CRMgeo pour les deux premiers, le pont pour le troisième) ; seul OWL-Time est importé directement par le dispositif, pour donner un référent temporel aux équivalences `nar:after`/`nar:before` du module narratif.

| Standard | Importé par | Rôle dans le dispositif |
|---|---|---|
| [OWL-Time](https://www.w3.org/TR/owl-time/){ target=_blank } | Pont (`ontologie.ttl`) | instants et intervalles temporels, fondement des relations d'Allen |
| [GeoSPARQL](https://ogc.org/standard/geosparql/){ target=_blank } | CRMgeo (2.0.1, avec WGS84) | géométries, entités spatiales, sérialisation des périmètres |
| [WGS84 pos](https://www.w3.org/2003/01/geo/wgs84_pos){ target=_blank } | CRMgeo | points géolocalisés (lat/long) |
