INSERT INTO interactions (virus_protein, host_protein, interaction_type, source, evidence_summary)
VALUES
('Spike', 'ACE2', 'Binding', 'UniProt + Literature (PMID:32225176)', 'Spike RBD binds ACE2 for host entry.'),
('Spike', 'TMPRSS2', 'Priming', 'Literature (PMID:32142651)', 'TMPRSS2 primes spike for membrane fusion.'),
('NSP1', 'RPS3A', 'Translation Inhibition', 'IntAct', 'NSP1 suppresses host mRNA translation machinery.'),
('ORF6', 'KPNA2', 'Immune Evasion', 'BioGRID', 'ORF6 perturbs STAT1 nuclear translocation.');
