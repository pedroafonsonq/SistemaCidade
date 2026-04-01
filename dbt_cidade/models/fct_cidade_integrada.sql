WITH hospital AS (SELECT * FROM {{ source('dataset_cidade', 'bronze_hospital') }}),
     escola   AS (SELECT * FROM {{ source('dataset_cidade', 'bronze_escola') }}),
     estrada  AS (SELECT * FROM {{ source('dataset_cidade', 'bronze_estrada') }}),
     ponte    AS (SELECT * FROM {{ source('dataset_cidade', 'bronze_ponte') }}),
     casa     AS (SELECT * FROM {{ source('dataset_cidade', 'bronze_casa') }})

SELECT
    h.id_cidade,
    h.data_ref,
    h.leitos_ativos,
    e.alunos_matriculados,
    est.km_asfaltados,
    p.capacidade_toneladas as limite_peso_ponte,
    c.habitantes as moradores_casa
FROM hospital h
         LEFT JOIN escola e USING (id_cidade, data_ref)
         LEFT JOIN estrada est USING (id_cidade, data_ref)
         LEFT JOIN ponte p USING (id_cidade, data_ref)
         LEFT JOIN casa c USING (id_cidade, data_ref)