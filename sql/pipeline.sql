-- ==========================================================
-- DrugBank ETL v1.0
-- Pipeline Import CSV -> MySQL
-- Author : Nguyen Vu Duy Quang
-- ==========================================================

USE drugbank_db;

SET FOREIGN_KEY_CHECKS = 0;

-- ==========================================================
-- STEP 1: Drugs
-- ==========================================================

LOAD DATA LOCAL INFILE 'csv/drugs.csv'
INTO TABLE drugs
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(
    drugbank_id,
    name,
    description,
    cas_number,
    unii,
    average_mass,
    monoisotopic_mass,
    state,
    indication,
    pharmacodynamics,
    mechanism_of_action,
    toxicity,
    metabolism,
    absorption,
    half_life,
    protein_binding
);

-- ==========================================================
-- STEP 2: Drug Synonyms
-- ==========================================================

LOAD DATA LOCAL INFILE 'csv/drug_synonyms.csv'
INTO TABLE drug_synonyms
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(
    drug_id,
    synonym,
    language,
    coder
);

-- ==========================================================
-- STEP 3: Drug Products
-- ==========================================================

LOAD DATA LOCAL INFILE 'csv/drug_products.csv'
INTO TABLE drug_products
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(
    drug_id,
    name,
    labeller,
    ndc_id,
    dosage_form,
    strength,
    route,
    country,
    source
);

-- ==========================================================
-- STEP 4: External Identifiers
-- ==========================================================

LOAD DATA LOCAL INFILE 'csv/drug_external_identifiers.csv'
INTO TABLE drug_external_identifiers
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(
    drug_id,
    resource,
    identifier
);

-- ==========================================================
-- STEP 5: Temporary Groups
-- ==========================================================

DROP TEMPORARY TABLE IF EXISTS tmp_groups;

CREATE TEMPORARY TABLE tmp_groups
(
    drug_id VARCHAR(20),
    group_name VARCHAR(100)
);

LOAD DATA LOCAL INFILE 'csv/drug_groups_raw.csv'
INTO TABLE tmp_groups
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(
    drug_id,
    group_name
);

INSERT IGNORE INTO `groups` (name)
SELECT DISTINCT TRIM(group_name)
FROM tmp_groups
WHERE TRIM(group_name) <> '';

INSERT IGNORE INTO drug_group_map
(
    drug_id,
    group_id
)
SELECT
    t.drug_id,
    g.id
FROM tmp_groups t
JOIN `groups` g
    ON TRIM(t.group_name) = g.name
WHERE TRIM(t.group_name) <> '';

DROP TEMPORARY TABLE tmp_groups;

-- ==========================================================
-- STEP 6: Temporary Categories
-- ==========================================================

DROP TEMPORARY TABLE IF EXISTS tmp_categories;

CREATE TEMPORARY TABLE tmp_categories
(
    drug_id VARCHAR(20),
    category VARCHAR(255),
    mesh_id VARCHAR(50)
);

LOAD DATA LOCAL INFILE 'csv/drug_categories_raw.csv'
INTO TABLE tmp_categories
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(
    drug_id,
    category,
    mesh_id
);

INSERT IGNORE INTO categories
(
    category,
    mesh_id
)
SELECT DISTINCT
    TRIM(category),
    mesh_id
FROM tmp_categories
WHERE TRIM(category) <> '';

INSERT IGNORE INTO drug_category_map
(
    drug_id,
    category_id
)
SELECT
    t.drug_id,
    c.id
FROM tmp_categories t
JOIN categories c
    ON TRIM(t.category) = c.category
WHERE TRIM(t.category) <> '';

DROP TEMPORARY TABLE tmp_categories;

-- ==========================================================
-- STEP 7: Partners
-- ==========================================================

LOAD DATA LOCAL INFILE 'csv/partners_raw.csv'
INTO TABLE partners
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(
    partner_id,
    name,
    organism,
    uniprot_id
);

-- ==========================================================
-- STEP 8: Drug Interactions
-- ==========================================================

LOAD DATA LOCAL INFILE 'csv/drug_interactions.csv'
INTO TABLE drug_interactions
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(
    drug_id,
    interact_drug_id,
    description
);

-- ==========================================================
-- STEP 9: Drug Partner Interactions
-- ==========================================================

LOAD DATA LOCAL INFILE 'csv/drug_partner_interactions.csv'
INTO TABLE drug_partner_interactions
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(
    drug_id,
    partner_id,
    interaction_type,
    known_action,
    action
);

SET FOREIGN_KEY_CHECKS = 1;

COMMIT;

SELECT 'DrugBank ETL Import Completed Successfully' AS STATUS;