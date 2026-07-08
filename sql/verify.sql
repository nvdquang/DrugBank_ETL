/********************************************************************
 DrugBank ETL v1.0
 Verify Imported Database

 Author : Nguyen Vu Duy Quang
********************************************************************/

USE drugbank_db;

-- ==========================================================
-- STEP 1
-- Record Count
-- ==========================================================

SELECT 'drugs' AS table_name, COUNT(*) AS total FROM drugs
UNION ALL
SELECT 'groups', COUNT(*) FROM groups
UNION ALL
SELECT 'categories', COUNT(*) FROM categories
UNION ALL
SELECT 'partners', COUNT(*) FROM partners
UNION ALL
SELECT 'drug_synonyms', COUNT(*) FROM drug_synonyms
UNION ALL
SELECT 'drug_products', COUNT(*) FROM drug_products
UNION ALL
SELECT 'drug_external_identifiers', COUNT(*) FROM drug_external_identifiers
UNION ALL
SELECT 'drug_group_map', COUNT(*) FROM drug_group_map
UNION ALL
SELECT 'drug_category_map', COUNT(*) FROM drug_category_map
UNION ALL
SELECT 'drug_interactions', COUNT(*) FROM drug_interactions
UNION ALL
SELECT 'drug_partner_interactions', COUNT(*) FROM drug_partner_interactions;

-- ==========================================================
-- STEP 2
-- Check NULL Primary Keys
-- ==========================================================

SELECT COUNT(*) AS missing_drug_id
FROM drugs
WHERE drugbank_id IS NULL;

SELECT COUNT(*) AS missing_partner_id
FROM partners
WHERE partner_id IS NULL;

-- ==========================================================
-- STEP 3
-- Orphan Records
-- ==========================================================

-- Synonyms

SELECT COUNT(*) AS orphan_synonyms
FROM drug_synonyms s
LEFT JOIN drugs d
ON s.drug_id=d.drugbank_id
WHERE d.drugbank_id IS NULL;

-- Products

SELECT COUNT(*) AS orphan_products
FROM drug_products p
LEFT JOIN drugs d
ON p.drug_id=d.drugbank_id
WHERE d.drugbank_id IS NULL;

-- External IDs

SELECT COUNT(*) AS orphan_external_identifiers
FROM drug_external_identifiers e
LEFT JOIN drugs d
ON e.drug_id=d.drugbank_id
WHERE d.drugbank_id IS NULL;

-- Drug Group

SELECT COUNT(*) AS orphan_group_map
FROM drug_group_map g
LEFT JOIN drugs d
ON g.drug_id=d.drugbank_id
WHERE d.drugbank_id IS NULL;

-- Drug Category

SELECT COUNT(*) AS orphan_category_map
FROM drug_category_map c
LEFT JOIN drugs d
ON c.drug_id=d.drugbank_id
WHERE d.drugbank_id IS NULL;

-- Drug Interaction

SELECT COUNT(*) AS orphan_interaction
FROM drug_interactions i
LEFT JOIN drugs d
ON i.drug_id=d.drugbank_id
WHERE d.drugbank_id IS NULL;

-- Partner Interaction

SELECT COUNT(*) AS orphan_partner_interaction
FROM drug_partner_interactions p
LEFT JOIN partners pa
ON p.partner_id=pa.partner_id
WHERE pa.partner_id IS NULL;

-- ==========================================================
-- STEP 4
-- Duplicate Check
-- ==========================================================

SELECT
drugbank_id,
COUNT(*) total
FROM drugs
GROUP BY drugbank_id
HAVING COUNT(*)>1;

SELECT
partner_id,
COUNT(*) total
FROM partners
GROUP BY partner_id
HAVING COUNT(*)>1;

-- ==========================================================
-- STEP 5
-- Empty Important Fields
-- ==========================================================

SELECT COUNT(*) AS drugs_without_name
FROM drugs
WHERE name='';

SELECT COUNT(*) AS drugs_without_description
FROM drugs
WHERE description='';

SELECT COUNT(*) AS drugs_without_indication
FROM drugs
WHERE indication='';

-- ==========================================================
-- STEP 6
-- Mapping Statistics
-- ==========================================================

SELECT
COUNT(*) AS total_group_mapping
FROM drug_group_map;

SELECT
COUNT(*) AS total_category_mapping
FROM drug_category_map;

SELECT
COUNT(*) AS total_partner_mapping
FROM drug_partner_interactions;

SELECT
COUNT(*) AS total_drug_interactions
FROM drug_interactions;

-- ==========================================================
-- STEP 7
-- Top Statistics
-- ==========================================================

SELECT
drug_id,
COUNT(*) AS total_synonyms
FROM drug_synonyms
GROUP BY drug_id
ORDER BY total_synonyms DESC
LIMIT 10;

SELECT
drug_id,
COUNT(*) AS total_products
FROM drug_products
GROUP BY drug_id
ORDER BY total_products DESC
LIMIT 10;

SELECT
drug_id,
COUNT(*) AS total_external_ids
FROM drug_external_identifiers
GROUP BY drug_id
ORDER BY total_external_ids DESC
LIMIT 10;

SELECT
drug_id,
COUNT(*) AS total_interactions
FROM drug_interactions
GROUP BY drug_id
ORDER BY total_interactions DESC
LIMIT 10;

-- ==========================================================
-- STEP 8
-- Partner Statistics
-- ==========================================================

SELECT
interaction_type,
COUNT(*) AS total
FROM drug_partner_interactions
GROUP BY interaction_type;

-- ==========================================================
-- STEP 9
-- Sample Data
-- ==========================================================

SELECT *
FROM drugs
LIMIT 10;

SELECT *
FROM drug_products
LIMIT 10;

SELECT *
FROM drug_interactions
LIMIT 10;

SELECT *
FROM partners
LIMIT 10;

-- ==========================================================
-- STEP 10
-- Database Summary
-- ==========================================================

SELECT
(SELECT COUNT(*) FROM drugs) AS drugs,

(SELECT COUNT(*) FROM groups) AS groups,

(SELECT COUNT(*) FROM categories) AS categories,

(SELECT COUNT(*) FROM partners) AS partners,

(SELECT COUNT(*) FROM drug_synonyms) AS synonyms,

(SELECT COUNT(*) FROM drug_products) AS products,

(SELECT COUNT(*) FROM drug_external_identifiers) AS external_ids,

(SELECT COUNT(*) FROM drug_group_map) AS group_mapping,

(SELECT COUNT(*) FROM drug_category_map) AS category_mapping,

(SELECT COUNT(*) FROM drug_interactions) AS drug_interactions,

(SELECT COUNT(*) FROM drug_partner_interactions) AS partner_interactions;

SELECT
'DrugBank Database Verification Completed Successfully'
AS STATUS;