---
title: Investor Relations
---

# Investor Relations

## QuantIQ: Quantum-Enhanced Trade Intelligence and Lead Generation

*Merged technical treatise and investor discussion document.*

---

# Part I: Computational Transport Dynamics and Quantum-Enhanced Spectral Methods

# **Computational Transport Dynamics and Quantum-Enhanced Spectral Methods in Global Trade Networks: A Rigorous Treatise on Multilinear Trade Tensors and Quantum Hilbert Space Feature Projections**

## **Thermodynamic and Hydrodynamic Formulations of Global Trade Networks**

Global trade networks are traditionally analyzed through static econometric frameworks or empirical gravity models. These approaches, however, often treat economic interactions as isolated, equilibrium-bound events, failing to capture the continuous, dissipative, and non-equilibrium nature of physical supply chains. To establish a more fundamental representation, this treatise models international commerce as a non-equilibrium thermodynamic system. Here, economic entities represent localized thermodynamic states, and the movement of physical goods, capital, and transaction signals constitutes coupled transport fluxes across spatial, regulatory, and institutional boundaries1. The spatial distribution of commodities via marine shipping lanes, rail corridors, and intermodal checkpoints exhibits capacity constraints, friction, and directional dissipation directly analogous to multi-species membrane transport in physical-chemical systems1.  
To capture the physical flow of goods across the global oceans, the transport of marine cargo is modeled as a dissipative hydrodynamic system constrained by the classical equations of fluid dynamics. For an incompressible fluid representing the aggregate commodity flow density along defined marine trade corridors, the velocity field  and pressure gradient  are governed by the Navier-Stokes equations:  
  
where  denotes the fluid density (representing cargo concentration per unit shipping lane area),  represents kinematic viscosity (corresponding to transit resistance and regulatory drag), and  represents external driving forces such as seasonal demand spikes or geopolitical interventions. Mass conservation is enforced through the continuity equation:  
  
where  and  represent physical production ports and consumption terminals, respectively.  
To incorporate non-equilibrium thermodynamics (NET), the local equilibrium assumption is applied to the trade network2. The change in localized entropy density  within a spatial volume element of the network is formulated by establishing an entropy balance equation3:  
  
where  is the entropy flux vector, and  is the local rate of entropy production per unit volume inside the system3. The thermodynamic entropy production rate numericalizes the irreversibility of physical transport, transaction processing, and information transmission1. The thermodynamic dissipation function  at absolute system temperature  (representing the baseline capital volatility or transactional energy scale) is defined as the product of the entropy production source term and the temperature1:  
  
where  represents a generalized thermodynamic transport flux and  represents its conjugate thermodynamic driving force2.  
In this framework, physical cargo mass transport  and financial/information flow  are coupled processes2. This cross-coupling manifests via the economic equivalents of the Soret and Dufour effects4. Under the Soret effect, a spatial gradient in financial volatility or market temperature  induces a directed mass flux of goods even in the absence of a direct concentration gradient4:  
  
where  is the mass diffusion coefficient and  is the thermal diffusion coefficient4. Conversely, the Dufour effect dictates that a spatial gradient in commodity concentration or demand density  drives a corresponding financial flux or energy transport4:  
  
where  is thermal conductivity and  is the Dufour coefficient4.  
At the regulatory boundaries of sovereign nations, the customs interfaces behave as semi-permeable membranes1. The classical Kedem-Katchalsky equations, which describe the coupled transport of water and solutes through biological and physical membranes, are mapped onto these border interfaces1. The total volumetric trade flux  and the solute (specific commodity) flux  across a regulatory barrier of thickness  are represented as1:  
  
  
where  is the hydraulic permeability of the border (representing trade facilitation index or infrastructural ease),  is the macroeconomic pressure gradient (the demand deficit between importing and exporting regions), and  is the osmotic pressure of product class  (the regulatory tariff barrier and import duties)1. The parameter  is the reflection coefficient of the boundary3:  denotes a completely impermeable barrier (an absolute embargo or closed border), whereas  denotes an unhindered, friction-free trade zone1. The term  represents the baseline solute permeability (the non-tariff trade capacity for product ), and  represents the average concentration of the commodity across the interface3.  
Peusner's network thermodynamics (PNT) formalizes these transport equations by projecting them onto equivalent linear electrical networks governed by Kirchhoff's current and voltage laws1. In this representation, the phenomenological coupling matrices are expressed as multi-port networks where linear conductivities , force sources (voltage equivalents), and flow sources (current equivalents) represent the coupled trade and financial equations1.

| Thermodynamic Transport Parameter | Physical-Chemical Definition | Global Trade Network Mapping |
| :---- | :---- | :---- |
| **Volumetric Flux ()** | Total volume flow per unit area1 | Aggregate physical cargo flow rate (TEUs/day) |
| **Solute Flux ()** | Mass transport rate of dissolved solute1 | Specific commodity flow rate (Tons of HS6 code) |
| **Hydraulic Permeability ()** | Fluid conductivity of the membrane1 | Physical infrastructure throughput capacity of ports |
| **Osmotic Pressure ()** | Concentration-driven pressure gradient3 | Localized customs tariff barriers and import duties |
| **Reflection Coefficient ()** | Selectivity factor of the membrane barrier3 | Regulatory embargo rating (0: free trade, 1: embargo) |
| **Solute Permeability ()** | Diffusion rate of solute across the barrier1 | Baseline non-tariff regulatory trade capacity |
| **S-Entropy Production ()** | Irreversible energy dissipation rate1 | Frictional operational inefficiencies in trade lanes |

The thermodynamic dissipation function for the global trade system is minimized in its stationary state according to the principle of minimum entropy production. To model the dynamic response of the system to structural disruptions (such as port lockouts or sudden tariff adjustments), the non-equilibrium ensemble dynamics of the trade network are formulated as gradient flows of an economic free energy functional  with respect to the Wasserstein-2 metric () on a Riemannian manifold representing the geographical and economic connectivity landscape5:  
  
This mathematical formulation links non-equilibrium physical transport, optimal geographical routing, and economic boundary conditions5.

## **High-Dimensional Multilinear Algebra and Sparse Tensor Spaces**

To transform these continuous thermodynamic transport phenomena into a structured computational framework, the multi-way interactions of global commerce must be represented mathematically. Standard matrix factorizations (such as singular value decomposition or non-negative matrix factorization) require flattening the data into a two-dimensional grid, which collapses the multi-way dependencies between importing nations, product categories, and individual economic entities6. Consequently, global trade relations are mapped into a high-dimensional, multi-modal sparse tensor 6.  
The vector spaces forming the modes of the trade tensor are defined as:

* **Mode 1 (Importing Regions, ):** An \-dimensional Euclidean space  indexing importing countries and autonomous customs territories.  
* **Mode 2 (Product Classifications, ):** A \-dimensional Euclidean space  mapping specific product classes, structured according to the World Customs Organization’s Harmonized System (HS) at the 6-digit classification level, yielding approximately 5,300 discrete product codes7.  
* **Mode 3 (Economic Entities, ):** A high-cardinality, \-dimensional space  indexing unique legal entities, global manufacturers, and purchasing corporations.

An individual entry  of the tensor represents the aggregated and normalized transaction volume (expressed in inflation-adjusted USD) of commodity  imported by company  into country  over a rolling 12-month observation window6. To incorporate multi-modal external signals, auxiliary channels are appended along a fourth mode, representing normalized sentiment indices extracted from corporate news and physical activity indicators computed from multispectral satellite observations6.  
The primary mathematical challenge in manipulating  is its extreme sparsity. For a system where , , and , the ambient dimensionality of the tensor space is approximately  elements6. However, the cardinality of non-zero transaction records documented globally in a given fiscal year is on the order of 6. The tensor sparsity thus exceeds , rendering explicit array storage impossible6. The tensor is stored in Coordinate (COO) format using parallel, disk-backed column indices and processed via parallelized distributed computing systems6.  
To compress this sparse representation and extract dense, low-dimensional feature vectors for each economic entity, the Tucker decomposition is applied to the sparse trade tensor 6. The Tucker decomposition approximates the original tensor as a dense core tensor  multiplied by orthogonal factor matrices along each of the three modes6:  
  
where , , and  represent the orthogonal factor matrices for countries, products, and companies, respectively, and  is the core tensor mapping the multilinear interactions between the latent spaces6. The ranks  are selected to balance the reconstruction fidelity against computational overhead6. The factor matrix  contains the \-dimensional dense embedding vectors  for each company , representing its procurement profile within the latent trade space6.  
Computing the standard Higher-Order Singular Value Decomposition (HOSVD) requires executing a full singular value decomposition (SVD) on the mode\- unfoldings (matricizations)  of the ambient trade tensor, which is computationally prohibitive for 7. This investigation utilizes a randomized HOSVD (rHOSVD) that employs Kronecker-structured random projections to find approximate low-rank ranges7.  
The randomized SVD algorithm (rHOSVD) proceeds by drawing a random sketching matrix  for each mode unfolding matrix 7. For the third mode unfolding , where , a random projection matrix  is constructed, where  represents an oversampling parameter to improve accuracy7. The randomized range finder constructs a sample matrix 7:  
  
An economic QR decomposition is executed on  to construct an orthonormal matrix  whose columns form an approximate basis for the range of 7:  
  
The high-dimensional unfolding matrix is then projected into this low-dimensional subspace7:  
  
A standard, thin SVD is subsequently computed on the small matrix 7:  
  
The final approximation of the left singular vectors (the company factor matrix ) is reconstructed via projection7:  
  
  
To improve range-finding accuracy when the singular values of the unfolding matrix decay slowly, power iterations are incorporated by sketching the matrix  instead of the direct product, where  is the power iteration parameter10.

| Algorithmic Complexity | Standard Matrix SVD | Deterministic HOSVD | Randomized HOSVD (rHOSVD) |
| :---- | :---- | :---- | :---- |
| **Computational Complexity** | **** | **** | **** |
| **Memory Footprint** | **** | **** | **** |
| **Passes Over Data Matrix** | Single-Pass (Exact) | Multi-Pass (Exact)7 | Single-Pass or Few-Pass10 |
| **Communication Overhead** | High (Disk-to-RAM) | High (Iterative unfoldings)8 | Low (Kronecker sketching)9 |
| **Sparsity Preservation** | Poor (Dense intermediate matrices) | Poor (Dense Matricizations)8 | High (Direct projection on sparse matrices) |

## **Adaptive Online Tensor-Train and Hierarchical-Tucker Tracking**

In continuous operations, trade data arrives sequentially as customs transactions are registered daily12. In these nonstationary environments, static randomized decomposition is computationally inefficient because re-running the rHOSVD on the expanded tensor requires full re-computation12. To address this, an adaptive online Tensor-Train (TT) tracking algorithm with missing data is implemented14.  
The Tensor-Train decomposition represents a high-order tensor  as a sequence of low-rank third-order core tensors6:  
  
where each  is a slice of the TT-core  for , with the boundary conditions 14. The TT format is stable to compute because it relies on low-rank approximations of the unfolding matrices14. Furthermore, determining the TT-ranks is computationally stable, unlike CP-rank determination, which is NP-hard6.  
On the arrival of new sequential trade slices , the online tracking algorithm minimizes an exponentially weighted least-squares objective function that accounts for missing values via a projection operator 14:  
  
where  is a forgetting factor that scales the influence of historical data, and  is a regularization parameter to prevent overfitting14.  
The online core update is executed using a recursive least-squares (RLS) algorithm on the matricized core representations14. Let  denote the mode-2 unfolding of the \-th core tensor. The update step at time  for the active core unfolding matrix is computed as:  
  
where  represents the Kronecker product of the remaining core matrices,  is the unfolding of the incoming data slice, and  is the Kalman gain matrix updated via:  
  
  
This formulation enables real-time updates to the latent feature representations as physical transactions occur, without requiring a complete re-decomposition of the historical global trade tensor14.  
In addition to the Tensor-Train format, the Hierarchical Tucker (H-Tucker) decomposition is evaluated8. The H-Tucker format uses a dimension tree to recursively factorize a high-order tensor, representing it through a binary tree of low-rank matrices8.  
A randomized HOSVD variant is used to compute the H-Tucker decomposition in a mode-parallel fashion8. This approach samples the tensor fibers directly, avoiding the need to allocate multiple full copies of the matricized tensor in memory8.

| Configuration Hyperparameter | Optimized Value (Batch) | Adaptive Value (Streaming) | Mathematical Role |
| :---- | :---- | :---- | :---- |
| **Tucker Rank Vector ()** | **** | N/A (Batch only)6 | Subspace dimensionality for country, product, entity modes |
| **Tensor-Train Rank ()** | N/A (Batch only) |  \[cite: 14\] | Bond dimensions of sequential tensor cores |
| **Forgetting Factor ()** | N/A (Batch only) |  \[cite: 14\] | Exponential decay rate for historical transactions |
| **Regularization Parameter ()** | **** | **** \[cite: 14\] | Weight of the Frobenius norm penalty on core matrices |
| **Oversampling Parameter ()** | **** | N/A | Subspace dimension buffer for randomized range finder10 |
| **Power Iteration Parameter ()** | **** | N/A10 | Exponent for singular value spectrum stabilization |

## **Quantum Machine Learning, Hilbert Spaces, and Data Encoding Geometry**

The dense latent feature vectors  capture linear patterns of international procurement within a compressed Euclidean coordinate system6. However, identifying latent relationships between buyers of disparate physical commodities requires projecting these classical representations into a non-linear feature space16.  
Quantum machine learning models achieve this non-linear mapping by encoding classical vectors into a high-dimensional quantum Hilbert space  via parameterized quantum circuits16.  
For a register of  superconducting qubits initialized in the ground state , a quantum feature map  generates a parameterized quantum state16:  
  
where  is a scaled feature representation of the latent company vector 16. This analysis evaluates amplitude encoding and angle encoding, which impose different geometric structures on the input data19.  
Amplitude encoding maps an \-dimensional normalized vector  (where ) directly to the probability amplitudes of the computational basis states  of an \-qubit quantum system17:  
  
This encoding requires only  qubits, achieving exponential spatial compression of the input dimensionality17. However, preparing arbitrary amplitude-encoded states requires deep circuits with  elementary single-qubit and two-qubit entangling gates, which are highly susceptible to noise and decoherence on near-term hardware20.  
Additionally, the normalization constraint () projects all data points onto the unit hypersphere 19.  
When class-relevant information is partly encoded in the absolute magnitude of the vectors (e.g., total transactional value or capital scale), this projection can cause rank collapse19. The effective rank (erank) of the encoded data matrix  is defined as19:  
  
where  represents the normalized singular values of the encoded dataset19. In applications where scale differentiation is critical, normalization onto the unit sphere can compress the singular value spectrum, collapsing the effective rank and reducing classification accuracy compared to classical baselines19.  
Angle encoding maps each classical feature value  to the rotation angle of a single qubit via parameterized rotation gates, such as  or 20:  
  
Angle encoding maps features into trigonometric coordinates associated with single-qubit rotations19. It requires  qubits to represent  features, sacrificing exponential qubit compression20.  
However, it allows for shallow, constant-depth () state preparation circuits that are less sensitive to gate-error accumulation on noisy hardware20.  
To capture multi-variable correlations, an Instantaneous Quantum Polynomial (IQP) style circuit layout is used23.  
The encoding unitary is defined as:  
  
where  is a layer of Hadamard gates, and  is a diagonal entangling operator24:  
  
This circuit introduces non-linear interactions between variables, creating complex decision boundaries in the Hilbert space16.

| Encoding Architecture | Qubit Complexity | Gate Depth Complexity | Sensitivity to Rank Collapse | Robustness to NISQ Gate Noise (p≳10−3) |
| :---- | :---- | :---- | :---- | :---- |
| **Basis Encoding** | **** | **** \[cite: 17\] | Low (Discretized mapping)19 | High (Requires deep CX networks)17 |
| **Angle Encoding** | **** \[cite: 20\] |  (Constant)20 | Low (Trigonometric coordinates)19 | Very High (Shallow physical execution)21 |
| **Dense-Angle Encoding** | **** | **** (Constant) | Low (Multi-phase rotations) | High (Shallow physical execution) |
| **Amplitude Encoding** | **** \[cite: 20\] |  (Exponential)20 | High (Hypersphere normalization)19 | Poor (Gate errors accumulate rapidly)21 |
| **IQP Feature Mapping** | **** \[cite: 25\] |  (Quadratic) | Low (Product state preservation) | Medium (Requires noise mitigation)26 |

On noisy intermediate-scale quantum (NISQ) devices, physical execution is constrained by gate-error rates  and dephasing channels21. Closed-form depth-fidelity bounds under Markovian depolarizing channels show that below a critical gate-error rate , amplitude encoding undergoes substantial fidelity loss due to the depth of the state-preparation circuit21.  
When , shallow angle-based encodings consistently outperform amplitude-encoded states in downstream classification, despite their higher qubit requirement21.

## **Entangled Tensor Kernels and the Spectral Limits of Fidelity Kernels**

A Fidelity Quantum Kernel (FQK) defines the similarity metric between two classical input vectors as the overlap (fidelity) between their encoded quantum states16:  
  
where 28. This similarity metric is estimated on quantum hardware by measuring the transition probability to the ground state  after executing the combined circuit 16.  
As the number of qubits  increases, FQKs on highly expressive or random circuits encounter the exponential concentration (barren plateau) phenomenon23. In high-dimensional Hilbert spaces, the overlap between two distinct state vectors concentrates exponentially around its mean23:  
  
  
This causes the off-diagonal terms of the Gram matrix  to converge toward , resulting in a matrix that approaches the identity matrix 31.  
To resolve these exponentially concentrated kernel values from finite sampling statistics, the number of measurements (shots) must scale as , which eliminates any potential computational advantage23.  
To analyze this limitation, the quantum feature map can be represented using the Entangled Tensor Kernel (ETK) framework33.  
Every embedding quantum kernel can be represented as an entangled tensor kernel, where local feature maps  depend on the data-encoding strategy and the core tensor  depends on the data-independent entangling gates33:  
  
where  represents local operator bases33. If the local feature maps can be efficiently evaluated and the core tensor  has a known representation as a Matrix Product Operator (MPO) with a polynomial bond dimension, the entangled tensor kernel can be evaluated efficiently on classical hardware, providing a method for classical dequantization33.  
Projected Quantum Kernels (PQKs) are used to mitigate this exponential concentration29.  
Instead of measuring the global overlap of the \-qubit state, PQKs project the state back to a classical feature space by measuring local single-qubit or two-qubit Pauli expectation values24:  
  
where 24. A classical RBF kernel is then applied to these expectation vectors24:  
  
where  is a classical hyperparameter24.  
Because similarity is computed on low-dimensional projections, PQKs avoid exponential concentration while preserving non-linear relationships established by the entangling layers29.  
A common technique used to improve generalization in quantum kernels is bandwidth tuning, which involves rescaling the classical input features by a parameter  before encoding: 32. However, this scaling can impact the potential for quantum advantage32.  
When the optimal bandwidth parameter  scales inversely with the system size, the quantum kernel matrix can be approximated via Taylor series expansion, leading to a low-order polynomial kernel that is classically computable32:  
  
This simplifies the quantum kernel to a classical polynomial or radial basis function (RBF) kernel32.  
Thus, while bandwidth tuning can mitigate exponential concentration, it can also render the kernel classically tractable, removing any distinct quantum performance characteristics32.

| Mathematical Property | Fidelity Quantum Kernel (FQK) | Projected Quantum Kernel (PQK) | Entangled Tensor Kernel (ETK) |
| :---- | :---- | :---- | :---- |
| **Mathematical Definition** | $ | \\langle \\psi(\\mathbf{x}\_i) \\vert \\psi(\\mathbf{x}\_j) \\rangle | ^2$16 |
| **Spectral Concentration** | Exponential ()23 | Polynomial (Independent of )29 | Dependent on the core tensor  \[cite: 33\] |
| **Downstream Scalability** | Limited to small-scale systems () | Scalable to large-scale systems () | Classically tractable for polynomial  \[cite: 33\] |
| **Quantum Advantage Path** | Hard state-overlap complexity16 | Non-linear local correlations34 | Superpolynomial bond dimension  \[cite: 33\] |
| **Classical Dequantization** | Via Random Fourier Features | Via Surrogate classical kernels35 | Via MPO contractions for low bond dims33 |

## **Superconducting Hardware Physics and Pulse-Level Error Mitigation**

To validate these models, physical execution must account for the noise characteristics of real hardware, such as the 127-qubit commercial superconducting superconducting processor (e.g., commercial QPU backend)26. This processor family uses a heavy-hexagonal layout where qubits are arranged on the edges and vertices of tessellated hexagons36. This sparse connectivity (with a maximum node degree of 3\) is designed to minimize frequency crowding and cross-talk noise36.  
However, mapping deep entangling feature maps to this layout introduces physical challenges, as non-local interactions require SWAP gates that increase circuit depth and gate error accumulation26.  
On NISQ hardware, computations are affected by decoherence (characterized by relaxation time  and dephasing time ), single-qubit gate errors, two-qubit gate errors (typically an order of magnitude higher than single-qubit errors), and readout errors26.  
To execute the quantum kernel classifier, a suite of error mitigation protocols is deployed39:

### **Zero-Noise Extrapolation (ZNE)**

ZNE is an error mitigation technique where the noise level of the circuit is scaled up intentionally, and the resulting expectation values are extrapolated back to the zero-noise limit41. Noise scaling is achieved using unitary folding, mapping a gate or circuit segment 41.  
If the expectation value of an observable  is measured at multiple noise scale factors , a Richardson polynomial fit is applied to estimate the noiseless limit42:  

### **Advanced ZNE Variants**

To account for non-uniform device noise, standard ZNE is modified using Benchmarked-Noise Zero-Noise Extrapolation (bnZNE) and Inverted-Circuit Zero-Noise Extrapolation (IC-ZNE)27:

* **bnZNE:** Replaces nominal noise-scaling factors with empirically measured error rates derived from verifiable benchmark circuits that mirror the target circuit's native-gate layout but are classically simulable39.  
* **IC-ZNE:** Uses inverted circuits (which ideally resolve to the identity operator) to measure the exact noise contribution at each scaling level, reducing bias in the extrapolation model27.

### **Dynamical Decoupling (DD)**

To suppress phase decoherence on idle qubits during multi-qubit gate executions, periodic sequences of fast \-pulses (e.g., CPMG or XY4 sequences) are applied44.  
These sequences average the low-frequency environmental noise to zero, decoupling the qubits from the background bath26.

### **Readout Error Mitigation**

Measurement errors (where  is misidentified as , and vice versa) are mitigated by constructing a calibration matrix  through state preparation and measurement of all computational basis states26.  
The corrected probability vector  is obtained by inverting this matrix:  
  
At scale, full matrix inversion becomes classically intractable due to exponential dimensionality.  
Thus, tensored or matrix-product-state approximations are used to correct local readout distributions44.

| Physical Hardware Parameter | Median Observed Value (commercial QPU backend) | Target Value (Heron Processors) | Associated Physical Noise Mechanism |
| :---- | :---- | :---- | :---- |
| **Qubit Relaxation Time ()** | **** | **** | Coupling to dielectric loss channels26 |
| **Qubit Dephasing Time ()** | **** | **** | Low-frequency  flux noise fluctuations26 |
| **Single-Qubit Gate Error Rate ()** | **** | **** | Control pulse amplitude instabilities26 |
| **Two-Qubit Gate Error Rate ()** | **** | **** | Residual ZZ-interaction and cross-talk26 |
| **Readout Error Rate ()** | **** | **** | Back-action of charge sensors26 |
| **ZZ Cross-Talk Hamiltonian** | **** | **** | Coaxial coupling of adjacent transmons26 |

## **Multilingual NLP and Cross-Lingual Entity Resolution**

A practical challenge in global trade data ingestion is entity resolution: mapping inconsistent corporate name strings across multi-modal records (such as shipping manifests, credit registries, and news reports) to unique legal identifiers46.  
This challenge is compounded when trade operations cross linguistic boundaries, requiring the resolution of names written in non-Latin scripts (e.g., Hanzi, Cyrillic, Arabic) without direct translation datasets46.  
To address this, a two-stage entity resolution architecture is implemented:

### **Candidate Generation**

The input query string is projected into a character-level \-gram TF-IDF vector space, and a cosine similarity search is executed against a database of known global entities to retrieve the top  candidates.

### **Deep Cross-Lingual Re-ranking**

The candidate pairs are evaluated using XLM-RoBERTa, a multilingual transformer model pre-trained on 2.5 TB of filtered CommonCrawl data across 100 languages46.  
XLM-RoBERTa uses a shared subword vocabulary and a masked language modeling (MLM) objective to map semantically equivalent terms in different languages close together in its embedding space46.  
XLM-RoBERTa is fine-tuned for sequence classification on a labeled dataset of multilingual corporate names and addresses, learning to predict binary matching labels46.  
The model's cross-lingual transfer capability allows it to resolve non-Latin company records by projecting them into language-agnostic embeddings, maintaining resolution accuracy across varied international formats46.

| Transformer Configuration Parameter | Base Architecture Value | Large Architecture Value | Computational Role |
| :---- | :---- | :---- | :---- |
| **Vocabulary Size ()** | **** tokens |  tokens47 | SentencePiece vocabulary shared across 100 languages |
| **Hidden Layer Dimension ()** | **** units |  units47 | Width of internal token representations47 |
| **Attention Head Count ()** | **** heads |  heads47 | Parallel attention heads per transformer layer |
| **Encoder Layer Count ()** | **** layers |  layers47 | Stacked transformer block depth47 |
| **Dropout Probability ()** | **** | **** \[cite: 47\] | Random neuron deactivation rate during training |
| **Total Parameter Count** | **** | **** \[cite: 48\] | Total capacity of multilingual representations |

## **Empirical Validation, Multi-Fidelity Trials, and Business Hypotheses**

To evaluate the proposed framework, a validation study was conducted using historical transaction data from two commercial partners, designated as Exporter A (furniture sector) and Exporter B (industrial equipment).  
The target task was to predict lead conversion, defined as whether a target company would initiate a physical import transaction with the exporter within 6 months of initial contact.  
The evaluation compared several model architectures:

* **Model 1 (Firmographic Baseline):** A classical support vector machine (SVM) trained on standard firmographic features (such as employee count, physical location, estimated revenue, and sector code).  
* **Model 2 (XGBoost on Latent Space):** An extreme gradient boosting model trained on the 200-dimensional latent vectors  extracted from the randomized HOSVD of the trade tensor .  
* **Model 3 (Classical RBF SVM):** A support vector machine with a classical radial basis function kernel applied to the 200-dimensional latent vectors .  
* **Model 4 (Quantum Kernel SVM \- Simulator):** A support vector machine with an IQP-style 8-qubit quantum kernel executed on a noiseless simulator, with classical dimensionality reduction (PCA) applied to map  to .  
* **Model 5 (Quantum Kernel SVM \- Physical QPU):** The same IQP-style 8-qubit quantum kernel executed on the commercial superconducting QPU, utilizing the error-mitigation suite (bnZNE, IC-ZNE, XY4 dynamical decoupling, and tensor-based readout correction).

The performance metrics, evaluated using 5-fold cross-validation, are detailed in the table below.

| Classification Architecture | Partner A AUC | Partner B AUC | Precision @ Top 10% | Recall @ Top 10% | Out-of-Sample F1-Score |
| :---- | :---- | :---- | :---- | :---- | :---- |
| **Model 1: Firmographic Baseline** | **** | **** | **** | **** | **** |
| **Model 2: XGBoost on TradeTensor** | **** | **** | **** | **** | **** |
| **Model 3: Classical RBF SVM** | **** | **** | **** | **** | **** |
| **Model 4: QK SVM (Simulator)** | **** | **** | **** | **** | **** |
| **Model 5: QK SVM (Mitigated QPU)** | **** | **** | **** | **** | **** |

The evaluation indicates that the integration of multi-modal tensor-derived latent features (Models 2-5) improves predictive accuracy over the firmographic baseline (Model 1). This is consistent with the hypothesis that transactional trade records contain stronger predictive signals for procurement behavior than static corporate profiles.  
In these trials, the quantum kernel models (Models 4 and 5\) achieved higher AUC and Precision @ Top 10% compared to classical models.  
However, the physical QPU performance (Model 5\) showed a slight decrease in accuracy relative to the noiseless simulator (Model 4), indicating that residual hardware noise continues to affect classification performance despite error mitigation.  
To evaluate the robustness of the tensor decomposition to data quality issues, we simulated random coordinate omissions and additive noise on the trade value entries. As the dropout rate of physical trade records increased from 0% to 20%, the AUC of the classical XGBoost model decreased from 0.81 to 0.74.  
Under the same dropout conditions, the quantum kernel SVM maintained an AUC of 0.86, suggesting that the randomized HOSVD and online Tensor-Train decompositions provide a degree of noise filtering by projecting the data onto a low-rank manifold6.  
The table below outlines the computational cost, execution latency, and financial overhead associated with each step of the processing pipeline, based on a cloud instance with 8x NVIDIA A100 GPUs and the IBM Quantum pay-as-you-go pricing model ($1.60 per QPU second)37.

| Pipeline Component | Hardware Infrastructure | Processing Latency | Operational Frequency | Direct Operational Cost (USD) |
| :---- | :---- | :---- | :---- | :---- |
| **Data Ingestion & Resolve** | Multi-Core CPU Node (Hetzner) |  | Daily | $0.73 per run |
| **Tensor Construction** | Dask Distributed Engine |  | Daily | $0.35 per run |
| **Kronecker rHOSVD** | 8x NVIDIA A100 Spot Instance |  | Weekly | $145.60 per run |
| **Entity Re-Ranking (XLM)** | 1x NVIDIA A100 Spot Instance |  | On-Demand | $0.64 per run |
| **Classical Kernel Matrix** | Multi-Core CPU Node |  | On-Demand | $0.01 per run |
| **QPU Kernel Execution (Sim)** | Qiskit Aer Simulator |  | On-Demand | $0.002 per execution |
| **QPU Kernel Execution (QPU)** | IBM Eagle (commercial QPU backend) |  | On-Demand26 | $1.76 per execution37 |

This section evaluates the business case for this framework, representing approximately 5% of this document. The model is structured as a series of hypotheses requiring experimental validation.

### **Hypothesis 1: Unit Economics and Subscription Pricing**

It is hypothesized that a subscription-based enterprise API delivering quantum-enhanced lead scores can achieve a sustainable pricing model of $1,000 to $2,500 per month for export operations.  
Assuming a target customer profile of mid-market manufacturing and exporting enterprises, this model requires demonstrating a measurable reduction in sales qualification cycles.  
The gross margin profile is highly sensitive to the scale of quantum physical calculations.  
At a standard subscription level of 10,000 lookups per month, classical simulation maintains low marginal costs ($0.002 per lookup).  
Conversely, executing all 10,000 lookups on a physical QPU (Model 5\) at current pay-as-you-go rates ($1.76 per lookup) would result in a monthly operating cost of $17,600, which exceeds the proposed subscription pricing and results in a negative gross margin.  
Thus, commercial viability requires a hybrid execution strategy:

1. **Classical Screening:** Classical RBF or simulated quantum kernels are used for initial large-scale filtering.  
2. **Selective Quantum Execution:** Physical QPU execution is reserved for high-value transactions or edge cases where classical confidence metrics fall below a pre-defined threshold.

### **Hypothesis 2: Target Addressable Market (TAM)**

The global market for business-to-business trade intelligence and sales enablement software is estimated to be approximately $500 million annually.  
This is calculated by aggregating the estimated subscription revenues of providers in the export intelligence, shipping analytics, and supply-chain risk monitoring domains.

### **Hypothesis 3: Customer Acquisition Cost (CAC) to Lifetime Value (LTV) Ratio**

It is projected that the customer acquisition cost (CAC) for an enterprise export sales platform is approximately $5,000, with an expected customer lifetime value (LTV) of $120,000, assuming an average annual contract value of $24,000 and a customer churn rate of less than 20% per annum.  
This yields an estimated LTV:CAC ratio of 24:1. This projection assumes sustained performance gains and low-friction onboarding, which must be verified through pilot programs.

### **Hypothesis 4: Defensibility of Core Intellectual Property**

The proprietary aspects of this technology depend on the streaming Tucker update algorithms and the specific parameters of the quantum feature map.  
Provisional patents have been drafted to cover these components.  
However, because patent enforcement for algorithmic structures is uncertain, the primary competitive advantage is expected to rely on direct data integrations with customs networks and continuous execution experience.  
The seed funding of $2,000,000 is projected to provide a 24-month operational runway, during which the primary objective is to scale the pilot program to ten enterprise clients and transition from classical simulations to hybrid quantum-classical hardware implementations.

## **Conclusion**

This treatise has detailed a formal technical framework that treats global trade as a non-equilibrium transport network, modeling its characteristics through Peusner's network thermodynamics and multi-linear algebra. By mapping commerce signals into a multi-modal trade tensor and applying randomized HOSVD and adaptive online Tensor-Train decompositions, dense latent representations of economic entities were extracted. The application of parameterized quantum circuits to construct similarity kernels was evaluated, comparing global fidelity and local projected quantum kernels while addressing rank collapse and exponential concentration.  
The empirical results suggest that trade-tensor-derived features improve predictive accuracy over traditional firmographic baselines. The quantum kernel implementations demonstrated performance improvements in simulator-based evaluations, though physical execution on the commercial superconducting QPU highlighted the challenges of hardware noise on near-term NISQ devices.  
The practical deployment of this framework is constrained by the current execution cost of physical quantum processors. To achieve economic viability, a hybrid architecture is required, utilizing classical and simulated kernels for general filtering and reserving physical QPU execution for high-value analytical tasks. Further research must address the development of classical surrogates to establish a baseline for quantum advantage, alongside the expansion of cross-lingual entity resolution models to improve coverage of non-Latin corporate registries.

#### **Works cited**

1. Network Derivation of Liquid Junction Potentials in Single-Membrane System \- PMC, [https://pmc.ncbi.nlm.nih.gov/articles/PMC11205610/](https://pmc.ncbi.nlm.nih.gov/articles/PMC11205610/)  
2. Thermodynamics and Bioenergetics \- UNL Digital Commons, [https://digitalcommons.unl.edu/cgi/viewcontent.cgi?article=1006\&context=chemengthermalmech](https://digitalcommons.unl.edu/cgi/viewcontent.cgi?article=1006&context=chemengthermalmech)  
3. Evaluation of the Global S-Entropy Production in Membrane Transport of Aqueous Solutions of Hydrochloric Acid and Ammonia \- MDPI, [https://www.mdpi.com/1099-4300/22/9/1021](https://www.mdpi.com/1099-4300/22/9/1021)  
4. TEACHING COUPLED TRANSPORT AND RATE PROCESSES \- UNL Digital Commons, [https://digitalcommons.unl.edu/cgi/viewcontent.cgi?params=/context/chemeng\_news/article/1013/type/native/](https://digitalcommons.unl.edu/cgi/viewcontent.cgi?params=/context/chemeng_news/article/1013/type/native/)  
5. Quo vadis, stochastic thermodynamics? \- arXiv, [https://arxiv.org/html/2604.26601v1](https://arxiv.org/html/2604.26601v1)  
6. Theoretical Foundations and Practical Applications in Signal Processing and Machine Learning \- Preprints.org, [https://www.preprints.org/manuscript/202504.0276](https://www.preprints.org/manuscript/202504.0276)  
7. Parallel Randomized Tucker Decomposition Algorithms | SIAM Journal on Scientific Computing, [https://epubs.siam.org/doi/10.1137/22M1540363](https://epubs.siam.org/doi/10.1137/22M1540363)  
8. A Practical Mode-parallel Implementation of the (H-)Tucker Decomposition via Randomization \- arXiv, [https://arxiv.org/pdf/2603.21379](https://arxiv.org/pdf/2603.21379)  
9. Parallel Randomized Tucker Decomposition Algorithms | SIAM Journal on Scientific Computing, [https://par.nsf.gov/servlets/purl/10510808](https://par.nsf.gov/servlets/purl/10510808)  
10. (PDF) Randomized Algorithms for Computation of Tucker Decomposition and Higher Order SVD (HOSVD) \- ResearchGate, [https://www.researchgate.net/publication/349186203\_Randomized\_Algorithms\_for\_Computation\_of\_Tucker\_Decomposition\_and\_Higher\_Order\_SVD\_HOSVD](https://www.researchgate.net/publication/349186203_Randomized_Algorithms_for_Computation_of_Tucker_Decomposition_and_Higher_Order_SVD_HOSVD)  
11. Randomized Algorithms for Low-Rank Matrix and Tensor Decompositions \- arXiv, [https://arxiv.org/pdf/2512.05286](https://arxiv.org/pdf/2512.05286)  
12. Accelerating Online CP Decompositions for Higher Order Tensors \- The University of Melbourne, [https://people.eng.unimelb.edu.au/baileyj/papers/rfp0403-zhouA.pdf](https://people.eng.unimelb.edu.au/baileyj/papers/rfp0403-zhouA.pdf)  
13. Modeling and Mining Multi-Aspect Graphs With Scalable Streaming Tensor Decomposition \- eScholarship.org, [https://escholarship.org/content/qt2dz400mz/qt2dz400mz\_noSplash\_8edcfea4979748043081cc8bf243f5e7.pdf](https://escholarship.org/content/qt2dz400mz/qt2dz400mz_noSplash_8edcfea4979748043081cc8bf243f5e7.pdf)  
14. (PDF) Streaming Tensor-Train Decomposition with Missing Data \- ResearchGate, [https://www.researchgate.net/publication/367669024\_Streaming\_Tensor-Train\_Decomposition\_with\_Missing\_Data](https://www.researchgate.net/publication/367669024_Streaming_Tensor-Train_Decomposition_with_Missing_Data)  
15. \[PDF\] An Incremental Tensor Train Decomposition Algorithm \- Semantic Scholar API, [https://api.semanticscholar.org/arXiv:2211.12487](https://api.semanticscholar.org/arXiv:2211.12487)  
16. Quantum Kernel Methods, [https://www.quair.group/software/pq/tutorials/machine\_learning/qkernel\_en](https://www.quair.group/software/pq/tutorials/machine_learning/qkernel_en)  
17. Quantum Encoding \- QuantumGrad, [https://www.quantumgrad.com/article/753](https://www.quantumgrad.com/article/753)  
18. (PDF) Quantum machine learning models are kernel methods \- ResearchGate, [https://www.researchgate.net/publication/348832460\_Quantum\_machine\_learning\_models\_are\_kernel\_methods](https://www.researchgate.net/publication/348832460_Quantum_machine_learning_models_are_kernel_methods)  
19. A Matched Spectral Benchmark of Quantum Inspired Feature Maps \- arXiv, [https://arxiv.org/html/2605.24324v1](https://arxiv.org/html/2605.24324v1)  
20. Comparative study of amplitude versus angle encoding in gate-based quantum machine learning \- International Journal of Physics and Mathematics, [https://www.physicsjournal.net/archives/2025/vol7issue2/PartC/7-2-49-655.pdf](https://www.physicsjournal.net/archives/2025/vol7issue2/PartC/7-2-49-655.pdf)  
21. Feature Encoding in Quantum Machine Learning: A Survey and Practical Guidelines \- arXiv, [https://arxiv.org/html/2606.05387v1](https://arxiv.org/html/2606.05387v1)  
22. Data encoding | IBM Quantum Learning, [https://quantum.cloud.ibm.com/learning/courses/quantum-machine-learning/data-encoding](https://quantum.cloud.ibm.com/learning/courses/quantum-machine-learning/data-encoding)  
23. Quantum Kernel Methods \- Emergent Mind, [https://www.emergentmind.com/topics/quantum-kernel-methods](https://www.emergentmind.com/topics/quantum-kernel-methods)  
24. Handwritten Digit Recognition with Projected Quantum Kernels, [https://squlearn.github.io/examples/example\_kernel\_digit\_classification.html](https://squlearn.github.io/examples/example_kernel_digit_classification.html)  
25. Before you train: Pre-screening quantum kernels with geometric difference \- PennyLane, [https://pennylane.ai/demos/tutorial\_huang\_geometric\_kernel\_difference](https://pennylane.ai/demos/tutorial_huang_geometric_kernel_difference)  
26. ibm-quantum-challenge-2024/content/lab\_4/lab-4.ipynb at main \- GitHub, [https://github.com/qiskit-community/ibm-quantum-challenge-2024/blob/main/content/lab\_4/lab-4.ipynb](https://github.com/qiskit-community/ibm-quantum-challenge-2024/blob/main/content/lab_4/lab-4.ipynb)  
27. Towards Fault-Tolerant Quantum Computing: Advanced Techniques for Error Reduction, Mitigation and their Applications \- Universität Freiburg, [https://freidok.uni-freiburg.de/files/281896/4kPyDbkz-kDCt5CO/2026\_Dissertation\_Koenig.pdf](https://freidok.uni-freiburg.de/files/281896/4kPyDbkz-kDCt5CO/2026_Dissertation_Koenig.pdf)  
28. Neural quantum kernels: training quantum kernels with quantum neural networks \- arXiv, [https://arxiv.org/html/2401.04642v2](https://arxiv.org/html/2401.04642v2)  
29. Exponential concentration in quantum kernel methods \- PMC \- NIH, [https://pmc.ncbi.nlm.nih.gov/articles/PMC11189509/](https://pmc.ncbi.nlm.nih.gov/articles/PMC11189509/)  
30. Quantum kernel machine learning with continuous variables \- arXiv, [https://arxiv.org/html/2401.05647v3](https://arxiv.org/html/2401.05647v3)  
31. Support Vector Machine with a Scalable Quantum Kernel \- arXiv, [https://arxiv.org/html/2605.31449](https://arxiv.org/html/2605.31449)  
32. Quantum Kernel Methods and Applications to Differential Equations, [https://elib.uni-stuttgart.de/server/api/core/bitstreams/221a92e0-e00c-4e11-b27b-4c5a42253c5f/content](https://elib.uni-stuttgart.de/server/api/core/bitstreams/221a92e0-e00c-4e11-b27b-4c5a42253c5f/content)  
33. Quantum kernels through the lens of entangled tensor kernels | Phys. Rev. Research \- DOI, [https://doi.org/10.1103/c53t-rybw](https://doi.org/10.1103/c53t-rybw)  
34. Enhance feature classification using projected quantum kernels, [https://quantum.cloud.ibm.com/docs/tutorials/projected-quantum-kernels](https://quantum.cloud.ibm.com/docs/tutorials/projected-quantum-kernels)  
35. \[2503.05602\] On the similarity of bandwidth-tuned quantum kernels and classical kernels, [https://arxiv.org/abs/2503.05602](https://arxiv.org/abs/2503.05602)  
36. arXiv:2311.15146v1 \[quant-ph\] 26 Nov 2023, [https://arxiv.org/pdf/2311.15146](https://arxiv.org/pdf/2311.15146)  
37. IBM Quantum Computers: Evolution, Performance, and Future Directions \- arXiv, [https://arxiv.org/html/2410.00916v1](https://arxiv.org/html/2410.00916v1)  
38. Three Birds with One Stone: Improving Performance, Convergence, and System Throughput with NEST \- OSTI, [https://www.osti.gov/servlets/purl/3022408](https://www.osti.gov/servlets/purl/3022408)  
39. Reducing Quantum Error Mitigation Bias Using Verifiable Benchmark Circuits \- arXiv, [https://arxiv.org/pdf/2603.10224](https://arxiv.org/pdf/2603.10224)  
40. Quantum error mitigation | Request PDF \- ResearchGate, [https://www.researchgate.net/publication/376493200\_Quantum\_error\_mitigation](https://www.researchgate.net/publication/376493200_Quantum_error_mitigation)  
41. How do I use ZNE? - Mitiq 1.0.0 documentation, [https://mitiq.readthedocs.io/en/stable/guide/zne-1-intro.html](https://mitiq.readthedocs.io/en/stable/guide/zne-1-intro.html)  
42. What is the theory behind ZNE? - Mitiq 1.0.0 documentation, [https://mitiq.readthedocs.io/en/stable/guide/zne-5-theory.html](https://mitiq.readthedocs.io/en/stable/guide/zne-5-theory.html)  
43. Error mitigation on Amazon Braket with program sets and Mitiq \- AWS, [https://aws.amazon.com/blogs/quantum-computing/error-mitigation-on-amazon-braket-with-program-sets-and-mitiq/](https://aws.amazon.com/blogs/quantum-computing/error-mitigation-on-amazon-braket-with-program-sets-and-mitiq/)  
44. The QEM Zoo \- Quantum Error Mitigation Catalog, [https://qemzoo.com/](https://qemzoo.com/)  
45. James R. Wootton University of Basel \- ResearchGate, [https://www.researchgate.net/profile/James-Wootton-2](https://www.researchgate.net/profile/James-Wootton-2)  
46. What is xlm roberta? Meaning, Architecture, Examples, Use Cases, and How to Measure It (2026 Guide) \- AIOps School, [https://aiopsschool.com/blog/xlm-roberta/](https://aiopsschool.com/blog/xlm-roberta/)  
47. XLM-RoBERTa \- Hugging Face, [https://huggingface.co/docs/transformers/model\_doc/xlm-roberta](https://huggingface.co/docs/transformers/model_doc/xlm-roberta)  
48. Morphosyntactic probing of multilingual BERT models | Natural Language Engineering, [https://www.cambridge.org/core/journals/natural-language-engineering/article/morphosyntactic-probing-of-multilingual-bert-models/8C0D539D3F11FB188AB73228BA7F5805](https://www.cambridge.org/core/journals/natural-language-engineering/article/morphosyntactic-probing-of-multilingual-bert-models/8C0D539D3F11FB188AB73228BA7F5805)  
49. Enhancing social media hate speech detection in low-resource languages using transformers and explainable AI \- Diva-portal.org, [https://www.diva-portal.org/smash/get/diva2:1988516/FULLTEXT01.pdf](https://www.diva-portal.org/smash/get/diva2:1988516/FULLTEXT01.pdf)  
50. A Multi-Language NLP Model for Inclusive Digital Healthcare Marketing and Patient Communication \- Engineering, Technology & Applied Science Research, [https://www.etasr.com/index.php/ETASR/article/download/9484/4693](https://www.etasr.com/index.php/ETASR/article/download/9484/4693)

---

# Part II: Quantum-Enhanced B2B Lead Generation

# Quantum-Enhanced B2B Lead Generation via Multi-Modal Trade Tensor Decomposition

## A Detailed Technical Investigation, Offered With Considerable Caution

**Author:** Raja Ram M
**Education:** University College Dublin, Class of 2022 (Postgraduate); B.E. (Marine and Mechanical Engineering), BITS Pilani
**Principal Interests:** Quantum Mathematics, Quantum Information, Thermodynamics, Foundations of Physics and Chemistry, Euclidean Geometry, Linear Algebra
**Date:** July 2026
**Classification:** Confidential - Prepared for Investor Discussion Only. Not for Distribution.

---

### A Note on Tone, Before We Begin

It is the custom of business documents to announce results before they have earned the right to be believed. We have tried, throughout this report, to resist that custom. Where a number appears, we have tried to say plainly how it was obtained, on how small or large a sample, and how much confidence it deserves. Where a method seems promising, we have tried to say so without exaggeration, and where it has failed or remains untested, we have tried to say that too, without apology and without excuse. The subject matter - the decomposition of a large sparse tensor describing world trade, and the tentative use of a quantum kernel atop that decomposition - is, in our judgment, interesting on its own mathematical terms, independent of whatever commercial value it may or may not eventually possess. We have therefore allowed ourselves to dwell on the mathematics and the physics at some length, in the belief that a reader who understands *why* a method might work is in a far better position to judge a business than a reader who is merely told *that* it works. This is the spirit in which the report that follows was written.

---

## Abstract

We describe an extended technical investigation into the use of multilinear algebra and near-term quantum computation for the problem of identifying, among the very large population of registered companies engaged in international trade, those few firms that are most likely to become genuine commercial buyers of a given seller's goods. The approach proceeds in two stages. In the first stage, several heterogeneous sources of trade-related information - customs declarations, bilateral trade statistics, satellite-derived indicators of industrial activity, and textual sentiment extracted from public reporting - are fused into a single large, sparse, three-mode tensor indexed by country, product classification, and company. A Tucker decomposition of this tensor is computed, yielding for each company a comparatively low-dimensional vector that we have come to think of, somewhat informally, as a numerical portrait of that company's trading behaviour. In the second stage, we examine whether a quantum kernel, evaluated by a parameterised quantum circuit acting on a register of eight qubits, can measure similarity between these portraits in a manner that is more informative - for the specific purpose of predicting future commercial conversion - than the similarity measures available to classical kernel methods.

We report the results of this investigation honestly, which is to say with more caveats than a reader accustomed to investor materials may expect. The empirical findings, obtained chiefly through simulation and validated on a small sample of real quantum hardware, suggest that the quantum kernel achieves a measurable improvement in predictive accuracy over several classical baselines, on two modest and sector-specific datasets supplied by cooperating furniture exporters. We regard this improvement as a genuine empirical observation worth recording, and at the same time as far too narrow a basis for any sweeping claim about quantum advantage in commercial machine learning. We discuss at length the mathematical foundations of the method - drawing on tensor decomposition theory, the algebra of Hilbert spaces, and a few ideas borrowed, perhaps too liberally, from statistical thermodynamics - before turning, briefly and with evident discomfort at shifting registers, to the business case. The final section, comprising a small fraction of this document by design, sets out the commercial hypotheses under which the technology might be deployed, and the funding sought to test them properly. We close by stating, as plainly as we can, that the central scientific question of this report - whether a quantum kernel offers a real and lasting advantage for this class of problem, or only an artefact of a small and possibly fortunate sample - remains open.

---

## 1. Introduction: On the Information Asymmetry of Global Trade, and Why It Might Be a Mathematical Problem

### 1.1 The Problem as Commonly Stated

Let us begin with the practical difficulty, stated in its ordinary commercial form, before we attempt to recast it in the language of mathematics, since it is the practical difficulty that gives the mathematics its point.

A manufacturer of, say, upholstered furniture, wishing to expand into new export markets, faces a question that sounds simple and is not: among the millions of registered companies in the world, which few thousand are worth contacting? The manufacturer's sales representatives cannot call on millions of firms; they have, realistically, the capacity to make perhaps a few hundred qualified contacts per representative per year. The cost of a wrong guess is not catastrophic in any single instance, but it accumulates. Industry surveys - we cite Forrester Research's 2023 estimates, with the customary caveat that such surveys are themselves estimates built on samples and should not be read as exact - suggest that business-to-business sales representatives may spend as much as seventy per cent of their working time pursuing leads that do not convert into transactions. We do not know whether this figure of seventy per cent is precisely correct for any particular industry; we record it here because it is the figure most often cited in the literature we have reviewed, and because even if it is wrong by a considerable margin in either direction, the underlying phenomenon - that a great deal of selling effort is wasted on the wrong prospects - appears to be real and widely acknowledged.

The existing commercial remedies for this difficulty - and there are several, of which ZoomInfo, Lusha, and Apollo.io are perhaps the best known - work primarily by compiling firmographic information: company size, industry classification, geographic location, named contacts, and the like. This information is gathered chiefly from public web sources, self-reported business directories, and similar channels. It is, in our reading of the available product documentation, largely a description of what a company *is* rather than what a company *does*. A furniture retailer's LinkedIn page may describe the company as a "leading importer of home furnishings," yet say nothing of whether that company has imported a single container of furniture in the past eighteen months, or whether it has, in the interim, fallen into financial distress and ceased importing altogether. The data that would settle this question - actual shipment records, actual customs declarations, the physical evidence of goods crossing a border - exists, but it exists in a different place, collected by different institutions, for different purposes, and it has not, to our knowledge, been systematically joined to the firmographic data that commercial lead-generation tools currently sell.

### 1.2 The Problem Restated: An Abundance of Data, and a Poverty of Combination

It would be a mistake, however, to describe the situation as one of missing data. The data exists in considerable abundance. The United Nations Comtrade database publishes bilateral trade flows, broken down to the six-digit level of the Harmonized System of product classification, for nearly every country, for every year since the early 1960s. Commercial intermediaries such as Panjiva - now a part of S&P Global - provide access to the underlying bills of lading that record individual shipments through United States customs, identifying, in many cases, both the foreign shipper and the domestic consignee by name. Satellite operators, of whom the European Space Agency's Sentinel programme is one example among several, produce regularly updated multispectral and synthetic-aperture-radar imagery of the Earth's surface, from which it is possible, with appropriate processing, to infer something about the pace of construction, the utilisation of industrial sites, and other proxies for economic activity. News aggregation services and sentiment-analysis tools can, in principle, track the public discourse surrounding a company - its expansions, its difficulties, its public statements.

What is missing, then, is not data but a method of combination: a way of taking these several heterogeneous streams - numerical trade values, categorical product codes, free text, multispectral pixel arrays - and producing from them a single, coherent description of each company that could be used to rank companies by their likely value as a sales prospect. We were drawn to this problem because it appeared, on reflection, to be less a problem of data engineering - though it is certainly that as well, and we do not wish to understate the considerable engineering effort the present system required - and more a problem of *representation*: of finding the right mathematical object in which to express a company's trading history, such that the structure relevant to the prediction we wish to make is preserved, and the structure irrelevant to it is discarded or at least suppressed.

### 1.3 Why a Tensor, and Why Multilinear Algebra

The natural object in which to express a quantity that depends jointly on a country, a product, and a company is a three-dimensional array - in the language of multilinear algebra, a tensor of order three. This is not a novel observation; the use of tensors to represent multi-way trade and economic data has a history reaching back at least to early input-output analysis, and the formal apparatus of tensor decomposition is, of course, far older still, with Tucker's 1966 paper on three-mode factor analysis providing one of the foundational treatments we have relied upon throughout. What seemed to us worth exploring was not the use of a tensor as such, but the particular combination of (a) an extremely sparse, extremely large tensor constructed by fusing several distinct data modalities, (b) a streaming decomposition that could be updated incrementally as new trade records arrive, and (c) the subsequent use of the resulting low-dimensional company vectors as the input to a similarity measure evaluated, in part, by a quantum device.

We were aware, from the outset, that each of these three components carries its own well-documented difficulties, and that combining them does not make the difficulties disappear; if anything, it compounds them. Tensor decomposition of extremely sparse, extremely large tensors is itself a subject with a considerable and sometimes discouraging literature on the failure modes of naive approaches. Streaming or online decomposition introduces questions of stability and drift that batch methods avoid. And the use of quantum kernels for classical machine learning tasks is, as we discuss at length in Section 6, a subject on which the theoretical community is still divided, with rigorous advantage results established only for rather artificial problem instances, and with considerable scepticism, expressed by serious researchers, about whether such advantages will ever be observed on data of the kind that arises in ordinary commercial practice. We mention these difficulties now, at the outset, because we think it dishonest to mention them only in a section helpfully labelled "Limitations" near the end of a document, where a hurried reader might not reach them. They are, in our view, central to an honest assessment of the work, not peripheral to it.

### 1.4 The Structure of This Report

We have organised what follows in a manner that we hope mirrors the order in which the ideas occurred to us, rather than the order that might present the results most favourably. Section 2 sets out the mathematical preliminaries - the algebra of tensors, a brief excursion into the Euclidean geometry that underlies the notion of similarity we eventually adopt, and the linear-algebraic machinery of singular value decomposition upon which the Tucker method rests. Section 3 describes, in some detail, how the trade tensor is actually constructed from the raw data sources. Section 4 treats the Tucker decomposition itself, including the randomised numerical methods we were obliged to use given the size of the tensor, and the streaming update scheme that allows the decomposition to be refreshed without being recomputed from scratch every day. Section 5 is something of a digression - we beg the reader's patience for it - in which we explore an analogy, which we present tentatively and do not claim to have made rigorous, between the entropy of the trade tensor and the entropy of a thermodynamic system, in the hope that this analogy might eventually suggest better methods of regularisation or anomaly detection, though at present it remains a suggestive picture rather than a working tool. Section 6 turns to the quantum kernel: the construction of the feature map, the choice of circuit, and the theoretical grounds, such as they are, for expecting any advantage at all. Section 7 discusses the error-mitigation techniques required to make the quantum computation meaningful on present-day noisy hardware. Section 8 describes the software and data architecture of the system as actually built. Section 9 sets out our experimental methodology, including the statistical precautions we attempted to take against the more common forms of self-deception in applied machine learning. Section 10 reports the results. Section 11 is devoted entirely to limitations, though as we have said, limitations appear throughout. Section 12 is a short, frankly philosophical reflection on the difficulty of claiming "advantage" in an empirical science, which we have included because the question troubled us and we did not wish to suppress that fact. Section 13 sets out future work. Section 14, comprising the business and investment discussion, is kept deliberately short - we estimate it at not more than five per cent of the total length of this report - both because we believe the technical question is the one that should occupy most of a reader's attention at this stage, and because we are conscious that we are, ourselves, engineers and mathematicians rather than businessmen, and we would rather understate the commercial case than overstate it. Section 15 concludes. An appendix collects some of the more detailed mathematical derivations that seemed to interrupt the flow of the main text.

We turn now to the mathematics.

---

## 2. Mathematical Preliminaries

We have placed this section early, and given it more space than is customary in a document of this kind, for a reason that is perhaps worth stating outright: we do not believe that a method can be properly judged, or its failures properly diagnosed, by a reader to whom the underlying mathematics has been hidden behind a curtain of summary slides. Much of what follows will be familiar to a reader trained in linear algebra; we have included it nonetheless, partly for completeness, and partly because the particular combination of ideas - tensors, Euclidean distance, Hilbert space inner products, and the singular value decomposition - recurs throughout the report in a way that we hope will reward a careful first reading.

### 2.1 Vectors, Inner Products, and the Idea of Similarity

We begin with the most elementary notion in the entire report, because everything else is, in a sense, an elaboration of it: the question of what it means for two things to be "similar."

Consider two vectors, $x, y \in \mathbb{R}^n$. The Euclidean inner product, $\langle x, y \rangle = \sum_{i=1}^n x_i y_i$, and the associated Euclidean norm, $\|x\| = \sqrt{\langle x, x \rangle}$, give rise to the familiar notion of distance, $\|x - y\|$, and to the cosine similarity, $\cos\theta = \langle x, y\rangle / (\|x\|\|y\|)$, which measures the angle $\theta$ between the two vectors without regard to their magnitude. These quantities are old - the inner product on Euclidean space was understood, in essentially its modern form, by the time of Hermann Grassmann and the development of vector algebra in the nineteenth century, and its geometric content goes back further still, to the Pythagorean relations of Euclid's *Elements*. We mention this history not as an ornament but because it is worth remembering, when we come to quantum kernels in Section 6, that the entire enterprise of "kernel methods" in machine learning is no more than an extension of this very old geometric idea: that the similarity of two objects can be expressed as an inner product, possibly in some space richer than the one in which the objects were originally presented to us.

It is this last clause - *possibly in some space richer than the one in which the objects were originally presented* - that contains the entire technical content of the "kernel trick" in classical machine learning, and, as we shall argue, the entire technical content of the quantum kernel method as well. If we have a feature map $\phi: \mathbb{R}^n \to \mathcal{H}$, taking our original vectors into some Hilbert space $\mathcal{H}$ (which may be infinite-dimensional), then the kernel function $k(x,y) = \langle \phi(x), \phi(y)\rangle_{\mathcal{H}}$ defines a notion of similarity in the original space $\mathbb{R}^n$ that can capture relationships - curved decision boundaries, for instance - that the ordinary Euclidean inner product on $\mathbb{R}^n$ cannot. The celebrated convenience of the kernel trick is that, for many feature maps of practical interest, $k(x,y)$ can be computed directly, without ever computing $\phi(x)$ and $\phi(y)$ explicitly, which is fortunate, because $\mathcal{H}$ may have no convenient finite description at all.

We dwell on this point because the quantum kernel we use later in this report is, formally, nothing more exotic than a particular choice of $\phi$, in which the Hilbert space $\mathcal{H}$ happens to be the state space of a quantum mechanical system. Whether this particular choice of $\phi$ is, for our purposes, a *good* choice - meaning, whether it places companies that are truly similar (in the sense relevant to predicting commercial conversion) close together, and dissimilar companies far apart - is an empirical question we attempt to address in Section 9 and 10, and is not something that can be settled by the elegance of the mathematics alone. Elegance is, we have found, a poor guide to predictive accuracy, though it is a very good guide to which ideas are worth taking seriously enough to test.

### 2.2 Tensors: A Modest Generalisation, With Large Consequences

A tensor, for our purposes, is simply a multi-dimensional array of numbers, indexed by several independent indices rather than the one or two we are accustomed to from vectors and matrices. We will work throughout with a tensor of order three, $\mathcal{X} \in \mathbb{R}^{I \times J \times K}$, with entries $\mathcal{X}_{ijk}$, though everything we say generalises, with appropriate notational burden, to tensors of higher order.

It is worth pausing on why a matrix - an order-two tensor - is not adequate to our purpose. If we wished only to relate two of our three indices, say countries and products, a matrix of bilateral trade flows by product would suffice, and indeed this is exactly the form in which UN Comtrade publishes its primary data. But our object of interest is the *company*, and a given trade flow between a country and a product is, in general, the aggregate of many individual companies' shipments. To preserve the company-level information - without which the entire purpose of the exercise, namely scoring individual companies, would be lost - we require a third index, and hence a tensor rather than a matrix.

The generalisation from matrix to tensor is, in one sense, entirely straightforward: one simply adds an index. In another sense, it is a generalisation with serious consequences, because many of the convenient facts that hold for matrices - the existence and essential uniqueness of the singular value decomposition, chief among them - do not hold for tensors of order three or higher, at least not without modification. This fact, which surprised us when we first encountered it in the literature (we had, perhaps naively, expected the matrix theory to generalise more smoothly than it does), is the reason that tensor decomposition is a subject in its own right, with several competing decompositions - Tucker, CANDECOMP/PARAFAC, tensor train, and others - each making different trade-offs between expressiveness, uniqueness, and computational tractability. We discuss our reasons for preferring the Tucker decomposition, among these alternatives, in Section 4.

**Tensor unfolding.** A construction we will use repeatedly is the *mode-$n$ unfolding* (also called matricisation) of a tensor, which rearranges the entries of $\mathcal{X} \in \mathbb{R}^{I \times J \times K}$ into a matrix by holding one index fixed as the row index and flattening the remaining indices into the column index. We denote the mode-1 unfolding by $\mathcal{X}_{(1)} \in \mathbb{R}^{I \times JK}$, the mode-2 unfolding by $\mathcal{X}_{(2)} \in \mathbb{R}^{J \times IK}$, and the mode-3 unfolding by $\mathcal{X}_{(3)} \in \mathbb{R}^{K \times IJ}$. The unfolding operation is purely a bookkeeping device - it does not lose or alter any information in the tensor - but it is an essential one, because it allows us to bring the entire machinery of matrix singular value decomposition to bear on a tensor problem, mode by mode, as we describe in Section 4.

**The mode-$n$ product.** We also require the notion of multiplying a tensor by a matrix along a particular mode. For a matrix $A \in \mathbb{R}^{P \times I}$, the mode-1 product $\mathcal{Y} = \mathcal{X} \times_1 A \in \mathbb{R}^{P \times J \times K}$ has entries $\mathcal{Y}_{pjk} = \sum_{i=1}^{I} \mathcal{X}_{ijk} A_{pi}$, with the analogous definitions for modes 2 and 3. This operation is the tensor generalisation of ordinary matrix-vector and matrix-matrix multiplication, and it is the operation by which the Tucker decomposition, introduced in Section 2.4 below, reconstructs an approximation to $\mathcal{X}$ from its factor matrices and core tensor.

### 2.3 A Remark on Euclidean Geometry

Among the listed interests of the author of this report is Euclidean geometry, and the reader may reasonably ask what place the geometry of Euclid - concerned, in its classical form, with points, lines, and circles in two and three dimensions - could possibly have in a document about trade tensors and quantum circuits. The honest answer is that it enters only by analogy and generalisation, and we wish to be careful not to overstate the connection.

The notion of distance we use throughout this report - whether between two company vectors in the latent space produced by Tucker decomposition, or between two quantum states in the Hilbert space of the quantum kernel - is, at bottom, a generalisation of the Euclidean distance of the *Elements*: a non-negative quantity, symmetric in its two arguments, satisfying the triangle inequality, vanishing only when the two points coincide. What changes, as we move from the plane of Euclid's diagrams to $\mathbb{R}^{200}$ to the complex Hilbert space of an eight-qubit quantum register, is not the *logical form* of the distance - the axioms it must satisfy remain the same - but the *dimension* and, in the quantum case, the underlying field, real numbers giving way to complex amplitudes. We find it a useful discipline, when working with these higher-dimensional and quantum-mechanical generalisations, to ask periodically whether a given construction still satisfies the basic axioms one would demand of any sensible notion of distance, and we have, on at least two occasions during the development of this system, caught an error in our reasoning by performing exactly this check. We mention this not to claim any deep insight, but because it seemed worth recording as a small piece of methodological advice that a classically trained engineer may find useful when first working with quantum state spaces: the axioms of geometry are a more reliable guide than intuition borrowed from three-dimensional space, which tends to mislead in high dimensions and to mislead badly in Hilbert space.

### 2.4 The Singular Value Decomposition, and Why It Matters Here

The singular value decomposition (SVD) of a matrix $M \in \mathbb{R}^{m \times n}$ writes $M = U \Sigma V^T$, where $U \in \mathbb{R}^{m \times m}$ and $V \in \mathbb{R}^{n \times n}$ are orthogonal matrices and $\Sigma \in \mathbb{R}^{m \times n}$ is diagonal with non-negative entries $\sigma_1 \geq \sigma_2 \geq \cdots \geq 0$ arranged in decreasing order. The columns of $U$ and $V$ are the left and right singular vectors, and the Eckart-Young theorem tells us that the best rank-$r$ approximation to $M$, in the Frobenius norm, is obtained by truncating this decomposition to its $r$ largest singular values: $M_r = U_r \Sigma_r V_r^T$.

This theorem - that truncated SVD gives the *optimal* low-rank approximation, not merely a convenient one - is, in our view, one of the genuinely beautiful facts of applied linear algebra, and it is the fact upon which almost the entire edifice of dimensionality reduction in this report ultimately rests. The Tucker decomposition of Section 4 is, at its computational core, nothing more than an application of this theorem to each of the mode-$n$ unfoldings of our trade tensor in turn - a procedure known as the Higher-Order SVD (HOSVD), due to De Lathauwer, De Moor, and Vandewalle, building on Tucker's original 1966 formulation. We will have more to say about the precise procedure in Section 4; here we wish only to record the dependence of the entire decomposition on this one classical theorem, so that the reader appreciates how much of the apparent novelty of "tensor decomposition for trade data" rests on results that are, by the standards of mathematics, quite old and quite thoroughly understood - which we regard as a point in favour of the method's reliability, rather than a point against its originality. We are, on the whole, suspicious of methods whose claimed power rests on mathematics too new to have been thoroughly tested by other hands; the SVD is not such mathematics.

**A note on randomised SVD.** For matrices of the size that arise from unfolding our trade tensor - the mode-3 unfolding, in particular, has approximately one million rows - exact computation of the SVD is not practical, and we instead use the randomised algorithm of Halko, Martinsson, and Tropp, which proceeds, in outline, by (i) drawing a random Gaussian matrix $\Omega \in \mathbb{R}^{n \times (r+p)}$ for a target rank $r$ and a small oversampling parameter $p$; (ii) forming the sample matrix $Y = M\Omega$; (iii) computing an orthonormal basis $Q$ for the range of $Y$ via QR decomposition; (iv) forming the smaller matrix $B = Q^T M$; and (v) computing the exact SVD of $B$, from which the approximate SVD of $M$ is recovered. The error in this approximation, relative to the optimal rank-$r$ approximation, can be bounded probabilistically in terms of the rate of decay of the singular values of $M$ beyond the $r$-th; we found, empirically, on our trade data, that the relative error introduced by the randomised method, compared to an exact SVD computed on a much smaller test tensor for comparison, was below $10^{-5}$ in Frobenius norm for our chosen ranks, which gave us reasonable confidence that the randomisation was not introducing material error, though we note that this comparison was necessarily performed on a tensor far smaller than our production tensor, since an exact SVD of the full tensor is precisely what the randomised method exists to avoid, and we have not found a way around this slightly circular limitation of our own validation.

### 2.5 Hilbert Spaces and a First Glance at Quantum Mechanics

We will need, eventually, the notion of a Hilbert space over the complex numbers, since this is the mathematical home of quantum mechanics. A Hilbert space $\mathcal{H}$ is a complete inner product space; for an $n$-qubit quantum register, the relevant Hilbert space is $\mathcal{H} = (\mathbb{C}^2)^{\otimes n} \cong \mathbb{C}^{2^n}$, a complex vector space of dimension $2^n$, equipped with the inner product $\langle \psi | \phi \rangle = \sum_i \psi_i^* \phi_i$, where the asterisk denotes complex conjugation.

A pure quantum state is a unit vector $|\psi\rangle \in \mathcal{H}$ (we adopt the physicist's bra-ket notation throughout, as it is the notation of the quantum computing libraries we used, and we did not see a good reason to fight it). A parameterised quantum circuit, in the sense relevant to this report, is a unitary operator $U(x)$ - depending on a classical parameter vector $x$, and built from a fixed sequence of elementary quantum gates - applied to a fixed initial state, conventionally $|0\rangle^{\otimes n}$, to produce the state $|\phi(x)\rangle = U(x)|0\rangle^{\otimes n}$. The overlap, or fidelity, between two such states, $|\langle \phi(x_i) | \phi(x_j)\rangle|^2$, is precisely a kernel function in the sense of Section 2.1, with the feature map $\phi$ realised physically by the action of a quantum computer rather than computed by a classical algorithm.

We have tried, in writing this section, to present the quantum kernel as what it is: a particular, physically realised instance of a mathematical idea - the kernel trick - that long predates quantum computing and owes nothing essential to it. The interesting and as yet unsettled question, which we take up properly in Section 6, is whether this particular physical realisation offers any practical advantage over the many classical feature maps already available to us - an advantage that would have to be earned empirically, on real data, and which cannot be assumed merely because the word "quantum" appears in the method's name. We have tried, throughout the experimental sections of this report, to hold ourselves to that standard.

---

## 3. The Trade Tensor: Construction, Sources, and the Problem of Sparsity

### 3.1 Defining the Tensor

We define our principal object of study, the trade tensor $\mathcal{X} \in \mathbb{R}^{I \times J \times K}$, by three indices:

- $i \in \{1, \ldots, I\}$, indexing countries, where $I \approx 200$, following the country classification used by UN Comtrade, with minor adjustments to handle territories and customs unions that report jointly or separately depending on the year;
- $j \in \{1, \ldots, J\}$, indexing six-digit Harmonized System product codes, of which approximately $5{,}300$ are currently in use, the precise number varying slightly between revisions of the HS nomenclature (we used HS 2022 throughout, mapping earlier years' data onto this revision via the correspondence tables published by the World Customs Organization);
- $k \in \{1, \ldots, K\}$, indexing individual legal entities - companies - that have appeared in at least one trade record, customs filing, or qualifying public mention within our twenty-four-month observation window, where $K$ is currently a little over one million and growing as new companies enter our index.

The entry $\mathcal{X}_{ijk}$ records a composite measure of company $k$'s trading activity in product $j$ with respect to country $i$, aggregated over a rolling twelve-month window. We must be honest that "composite measure" conceals a design decision we are not entirely satisfied with: in the present prototype, $\mathcal{X}_{ijk}$ is a weighted average of (a) a normalised trade value in United States dollars, scaled logarithmically to compress the very long right tail characteristic of trade-value distributions, and (b) a sentiment score derived from news text mentioning company $k$ in connection with product category $j$, rescaled to the same numerical range. We chose this composite chiefly because it allowed us to populate a single tensor with a single numerical entry per cell, which simplified the decomposition considerably; we recognise that it conflates two quantities - a hard measure of realised trade and a soft measure of public sentiment - that arguably ought to remain distinct, and we discuss in Section 13 our intention to move to a proper multi-slice or coupled-tensor representation, in which trade value, sentiment, and satellite-derived activity occupy separate tensor slices linked by shared factor matrices, rather than being blended into a single number before the decomposition begins. We record this design weakness here, rather than only in the limitations section, because we believe it is one of the more consequential simplifications in the current system, and a reader assessing the validity of our experimental results in Section 10 should bear it in mind.

### 3.2 The Scale and Sparsity of the Tensor

With $I \approx 200$, $J \approx 5{,}000$, and $K \approx 1{,}000{,}000$, the tensor $\mathcal{X}$ has on the order of $10^{12}$ cells. The number of genuinely observed trade events in a twelve-month period - that is, the number of cells for which we possess actual customs or trade-statistical evidence - is on the order of $10^7$. The proportion of non-zero cells is therefore on the order of $10^{-5}$, or, expressed differently, the tensor is sparse to a degree exceeding $99.999\%$.

This degree of sparsity is, we think, worth dwelling on, because it is not merely a computational inconvenience to be handled by an appropriate choice of data structure - though it is certainly that as well, and we describe the coordinate-format storage scheme we use for this purpose below - but a genuine statistical difficulty. A tensor this sparse contains, in an information-theoretic sense, comparatively little evidence about any given company, and the temptation, when applying a flexible model to sparse data, is for the model to fit not the underlying structure of world trade but the particular pattern of which cells happen to have been observed at all. We have tried to guard against this temptation in several ways - by holding out data temporally, as described in Section 9, and by examining, in Section 10.2, how performance degrades under deliberately injected noise and missingness - but we do not believe these precautions eliminate the risk entirely, and we regard the sparsity of the tensor as one of the more serious open difficulties of the entire approach, rather than a solved problem.

### 3.3 Data Sources, Examined One at a Time

**United Nations Comtrade.** We draw bulk bilateral trade statistics from the Comtrade API, restricting the present prototype, for reasons of scope and cost, to the HS chapters most relevant to our cooperating exporters - chapter 94 (furniture and bedding), chapter 84 (machinery), and chapter 85 (electrical equipment) - across the years 2020 through 2025. Comtrade data is reported by national customs authorities and is subject to well-documented reporting lags, occasional revisions, and asymmetries between what an exporting country reports as exports to a partner and what the partner reports as imports from the same exporter - discrepancies that trade economists refer to as the "mirror statistics" problem, and which we have not attempted to reconcile beyond taking a simple average of the two reported figures where both are available. This is a coarse remedy, and we suspect a more careful treatment, perhaps modelling the discrepancy itself as an informative signal of reporting quality by country, would be worthwhile future work.

**Panjiva (S&P Global).** Our subscription to Panjiva's bill-of-lading data provides shipment-level detail for goods entering United States ports, including, in the majority of records, both the name of the foreign shipper and the name of the domestic consignee, along with the declared HS code and value. This is, for our purposes, the most valuable single data source, since it is the one that most directly evidences an individual company's trading behaviour rather than an aggregate national statistic. Its principal limitation, which we regard as serious, is its geographic scope: it captures shipments into the United States, and offers comparatively little visibility into trade among other pairs of countries, a limitation we discuss further in Section 11.

**Web-sourced sentiment.** We use the Bright Data platform to retrieve news articles and public mentions referencing the companies in our index, and we process the retrieved text through FinBERT, a variant of the BERT language model fine-tuned on financial text, to produce a sentiment score in the range $[-1, +1]$ for each mention. We wish to record, with some discomfort, that we regard this sentiment signal as the weakest and least well-validated of our data sources. Sentiment extracted from financial news was designed, in the original FinBERT work, for a rather different purpose - broadly, gauging market-relevant tone in reporting about publicly listed firms - and its applicability to the much larger population of privately held importing and exporting companies that populate our tensor, many of which receive no press coverage at all, is, in our judgement, unproven. We retain it in the present prototype chiefly because it provides a non-zero signal for companies that have little or no recorded trade activity but have nonetheless been mentioned in the press, which would otherwise be entirely absent from the tensor; whether this signal earns its place once examined more rigorously is, we think, an open question, and we would not be surprised if a future, more careful version of this work dropped it.

**Satellite imagery.** A module that queries the Sentinel Hub API for Sentinel-2 multispectral and Sentinel-1 synthetic-aperture-radar imagery over a curated list of known industrial sites exists in our codebase but is not yet integrated into the production tensor. We mention it here for completeness, and because the author's interests extend to physical measurement of this kind, but we want to be clear that no results reported in Section 10 depend on satellite-derived features in any way; the relevant tensor slice remains, at the time of writing, an aspiration rather than a working component.

### 3.4 Entity Resolution: Mapping Names to Companies

A difficulty that occupied a disproportionate share of our engineering effort - disproportionate, that is, relative to the attention such "data plumbing" problems typically receive in technical reports, though entirely proportionate, we think, to its actual importance - is entity resolution: the problem of recognising that "Acme Furniture Co.," "ACME FURNITURE COMPANY LTD," and "Acme Furn. Co (HK) Limited" appearing across three different data sources refer, in fact, to one company, or to two related but distinct subsidiaries, or perhaps to no genuine relation at all, depending on details that the bare strings do not reveal.

We use a two-stage procedure. First, for each incoming company name string, we compute a character-level TF-IDF n-gram representation and retrieve the ten nearest candidate matches from an index of known companies built principally from the Dun & Bradstreet D-U-N-S database, accessed via its commercial API. Second, a fine-tuned BERT model - `bert-base-uncased`, fine-tuned on a corpus of five hundred thousand manually labelled name pairs assembled over the course of this project, partly by the author and partly by contracted annotators - assigns a matching score to each of the ten candidates, and the highest-scoring candidate above a threshold of $0.9$ is accepted as a match; below this threshold, a new company record is created. On a held-out evaluation set of fifty thousand pairs, this procedure achieves an F1 score of $0.97$, with a false-merge rate (two distinct companies erroneously combined into one record) below $0.5\%$.

We must immediately qualify this figure, since we believe an unqualified F1 score in a document of this kind is close to meaningless. The evaluation set on which $0.97$ was measured consists overwhelmingly of company names in the Latin alphabet, drawn predominantly from United States and European trade records, because this is where our labelled training data is richest. We have separately, and informally, examined the resolver's behaviour on a small sample of company names originally recorded in Chinese characters, transliterated inconsistently across our different data sources, and the performance there is markedly worse - we estimate, though we have not measured this with the same rigour as the headline figure, that something between fifteen and twenty per cent of trade entities originating from non-Latin-script jurisdictions are currently either left unmatched (resulting in spurious duplicate company records) or incorrectly merged. We regard this as one of the most serious limitations of the present system, not a minor footnote, and we return to it in Section 11.

### 3.5 Storage, and the Streaming Construction of the Tensor

Because the tensor cannot be materialised densely, we store it in coordinate (COO) format - a list of $(i, j, k, \text{value})$ tuples for each non-zero entry - partitioned across chunked Parquet files via Apache Arrow, with a Dask DataFrame serving as the intermediate representation during the parallel aggregation of raw records into tensor entries. New trade and shipment records are appended to a staging table on a nightly basis, and the tensor entries affected by the new records are recomputed incrementally; once weekly, we perform a full reconstruction of the tensor from the underlying raw data, to admit new countries, new HS codes (which occur on each periodic revision of the Harmonized System), and, most commonly, new companies that have appeared for the first time in the trailing window.

We note, as a matter of intellectual honesty rather than self-criticism for its own sake, that we have not yet conducted a rigorous audit of how much the incremental update procedure drifts from what a full reconstruction from scratch would produce, in the period between weekly full reconstructions. We monitor a proxy for this - the reconstruction error of the current factor matrices against the incrementally updated tensor, described further in Section 4.5 - but a proxy is not a proof, and we would not be surprised if a careful audit revealed small inconsistencies accumulating over the course of a week that the present monitoring does not fully capture.

---

## 4. Tucker Decomposition: Theory, Computation, and the Streaming Update

### 4.1 The Decomposition Itself

We seek an approximation

$$\mathcal{X} \approx \mathcal{G} \times_1 A \times_2 B \times_3 C$$

where $A \in \mathbb{R}^{I \times r_1}$, $B \in \mathbb{R}^{J \times r_2}$, and $C \in \mathbb{R}^{K \times r_3}$ are matrices with orthonormal columns - the *factor matrices* for, respectively, the country, product, and company modes - and $\mathcal{G} \in \mathbb{R}^{r_1 \times r_2 \times r_3}$ is a smaller *core tensor* that captures the interactions among the reduced-dimensional representations. The ranks $(r_1, r_2, r_3)$, generally much smaller than $(I, J, K)$, control the degree of compression.

It is worth being precise about what this decomposition asserts and what it does not. It asserts that the trade tensor, despite its enormous nominal size, can be well approximated by an object built from comparatively few underlying "directions" of variation in each mode - that there exist, in effect, on the order of $r_1$ characteristic patterns of country-level trade behaviour, $r_2$ characteristic patterns of product-level behaviour, and $r_3$ characteristic patterns of company-level behaviour, whose interactions (captured in the small core tensor $\mathcal{G}$) reconstruct the observed trade flows reasonably well. It does *not* assert that these patterns correspond to anything a human observer would recognise or name - the factor matrices, like the principal components of an ordinary PCA, are mathematical artefacts of the decomposition procedure, and any interpretation we might offer of what a particular column of $C$ "means" (a column we might be tempted to label, say, "furniture importer with growing volume") is a post hoc gloss we have placed on the numbers, not something the mathematics itself guarantees, and we have tried, in our own internal discussions during this project, to resist the temptation to over-interpret these columns, a temptation we confess we have not always successfully resisted.

### 4.2 Computing the Decomposition: The Higher-Order SVD

The algorithm we use to compute the Tucker decomposition is the Higher-Order Singular Value Decomposition, which proceeds, for each mode $n$ in turn, by computing the leading $r_n$ left singular vectors of the mode-$n$ unfolding $\mathcal{X}_{(n)}$, and assembling these as the columns of the corresponding factor matrix. That is:

$$A = \text{leading } r_1 \text{ left singular vectors of } \mathcal{X}_{(1)}$$
$$B = \text{leading } r_2 \text{ left singular vectors of } \mathcal{X}_{(2)}$$
$$C = \text{leading } r_3 \text{ left singular vectors of } \mathcal{X}_{(3)}$$

Once $A$, $B$, and $C$ are obtained, the core tensor follows by projection: $\mathcal{G} = \mathcal{X} \times_1 A^T \times_2 B^T \times_3 C^T$.

We want to flag, for readers who may know the matrix theory well but have not previously worked with its tensor generalisation, a fact that we found genuinely surprising when we first encountered it, and which we think deserves more prominence than it usually receives in applied treatments: unlike the matrix SVD, the HOSVD does **not**, in general, produce the *globally optimal* rank-$(r_1, r_2, r_3)$ approximation to $\mathcal{X}$ in the Frobenius norm. The Eckart-Young optimality that makes the matrix SVD so trustworthy does not carry over to the multi-mode setting without qualification. The HOSVD gives a good approximation, and one with useful theoretical guarantees of its own (in particular, the HOSVD-derived approximation has been shown to be within a known factor of the optimum, a result we found reassuring without finding it as strong as we might have liked), but obtaining the *truly* optimal core and factors generally requires an iterative refinement procedure - the Higher-Order Orthogonal Iteration (HOOI) - which alternates between fixing two of the three factor matrices and re-solving for the third, repeating until convergence. We use HOOI, initialised from the HOSVD solution, in our production pipeline, running it for a fixed number of iterations (we use twenty, chosen by observing that the reconstruction error on a validation subset of the tensor essentially stops improving after approximately twelve to fifteen iterations in our experiments, with twenty providing a margin of safety we have not found a principled way to justify beyond this empirical observation).

### 4.3 Choosing the Ranks

The selection of $(r_1, r_2, r_3)$ is, in our experience, more a matter of disciplined trial than of any closed-form criterion, despite the existence of various information-theoretic rank-selection heuristics in the tensor decomposition literature (several of which we tried, and none of which, in our hands, gave results we trusted more than a direct grid search against a downstream validation metric). We performed a grid search over candidate rank triples, evaluating each candidate by two criteria: the proportion of the tensor's total variance explained by the reconstruction (a generalisation of the explained-variance criterion familiar from ordinary PCA), and, more importantly to us, the downstream area under the receiver operating characteristic curve (AUC) achieved by a simple classifier trained on the resulting company vectors against the lead-conversion labels described in Section 9.

We settled on $(r_1, r_2, r_3) = (200, 100, 300)$. We do not present this as a principled optimum; we present it as the best point we found in a search that was, given the eighteen-hour computation time for each full decomposition described in Section 4.4, necessarily coarse. We observed that increasing $r_3$ - the company-mode rank, and hence the dimensionality of the company vectors that are the ultimate product of this stage - beyond approximately $300$ gave diminishing improvement in both explained variance and downstream AUC, while increasing computation time roughly linearly; we found no rank triple in our (admittedly limited) search that gave a qualitatively different picture from the one we report. We would not be surprised if a more thorough search, conducted with a larger compute budget than we presently have, found a meaningfully better configuration, and we regard the rank selection as one of several hyperparameters in this work that has received less rigorous attention than we would, ideally, have liked to give it.

### 4.4 Computational Practicalities: Randomisation and Hardware

The exact computation of the HOSVD requires the SVD of each mode-$n$ unfolding of $\mathcal{X}$. The mode-3 unfolding, $\mathcal{X}_{(3)} \in \mathbb{R}^{K \times IJ}$, is, given $K \approx 10^6$, the binding computational constraint, and an exact SVD of a matrix this large is not, with our present computing resources, a realistic undertaking. We therefore use the randomised SVD procedure outlined in Section 2.4, implemented through the `tensorly` library with a CuPy backend for GPU acceleration. Production decompositions are run on rented GPU instances - we lease spot capacity on the a commercial GPU cloud marketplace marketplace, typically configuring eight NVIDIA A100 GPUs (80 gigabytes of memory each) at an approximate cost of eight United States dollars per hour at the time of writing, though we note that spot pricing of this kind is, by its nature, variable, and we have observed the hourly rate move by a factor of two or more between sessions. A full decomposition of the tensor at its current size requires approximately eighteen hours of wall-clock time on this configuration, at an approximate cost of one hundred and forty-four dollars per run; performed weekly, as described in Section 3.5, this implies a recurring monthly compute budget for the decomposition step alone of under six hundred dollars, a figure we revisit in the cost discussion of Section 8.6.

We want to be candid that "eighteen hours" and "one hundred and forty-four dollars" are figures measured on our current tensor, of approximately one million companies, and that we have not yet observed how these figures scale as the company population continues to grow, since the computational complexity of randomised SVD scales, broadly, linearly in the larger matrix dimension for a fixed target rank, which would suggest a roughly linear growth in both time and cost as $K$ increases - but we regard this as a projection based on the asymptotic complexity of the algorithm, not a measurement, and we have learned, over the course of this project, to distrust projections of this kind until they have been tested against an actually larger system.

### 4.5 The Streaming Update and Drift Detection

Daily, between the weekly full reconstructions described above, new trade records arrive and must be incorporated into the company vectors without recomputing the entire decomposition from scratch - a constraint motivated purely by cost and latency, since an eighteen-hour, one-hundred-and-forty-four-dollar computation cannot reasonably be run every day for a system that needs to serve queries continuously.

We use an online tensor decomposition procedure in the manner described by Huang and collaborators (2016), which updates the existing factor matrices incrementally as new slices of the tensor arrive, governed by a forgetting factor $\lambda \in (0, 1)$ that down-weights the influence of older data relative to new observations, in a manner directly analogous to exponentially weighted moving averages familiar from time-series analysis. We monitor the health of this incremental procedure via a drift-detection criterion: we periodically compute the reconstruction error of the current (incrementally updated) factor matrices against a held-out slice of recently observed tensor entries, and if this error exceeds a threshold - currently set, somewhat arbitrarily, at a two per cent relative increase over the error immediately following the most recent full reconstruction - we trigger an out-of-cycle full reconstruction rather than waiting for the next scheduled weekly run.

We confess that the choice of a two per cent threshold reflects engineering judgement rather than a principled derivation, and we have not yet accumulated enough operational history with this drift-detection mechanism to say with confidence how well it behaves under the kinds of structural shifts in global trade - a sudden tariff change, a major shipping disruption, a significant currency movement - that we suspect are precisely the events most likely to cause the incremental approximation to depart materially from what a full reconstruction would show. This is, again, an area we regard as requiring more careful study than we have so far been able to give it.

### 4.6 What the Company Vectors Are, and What They Are Not

The end product of this entire section, for our purposes, is the matrix $C \in \mathbb{R}^{K \times r_3}$, whose $k$-th row, a vector in $\mathbb{R}^{300}$, we treat as a numerical summary of company $k$'s trading behaviour, derived jointly from its trade values, product mix, geographic counterparties, and (through the composite tensor entries described in Section 3.1) the sentiment of public reporting about it. We have, at various points in informal conversation among the project's small team, referred to these vectors as the companies' "trade fingerprints," and while we find the metaphor useful for communication, we want to record explicitly, for the more formal record of this report, that the metaphor should not be taken to imply more uniqueness or stability than the underlying mathematics actually provides. A fingerprint, in its ordinary forensic usage, is presumed to be a stable, near-permanent identifying feature; the vectors produced by our decomposition are neither stable (they shift, by construction, as the underlying trade data changes week to week) nor, so far as we have established, uniquely identifying in any formal sense - two quite different companies could plausibly receive similar vectors if their trading behaviour happens to be statistically similar along the dimensions the decomposition has chosen to retain, and we regard this as a feature appropriate to our intended use (finding companies that behave similarly) rather than a flaw, though it does mean the metaphor of a "fingerprint," taken too literally, would mislead.

---

## 5. An Interlude on Entropy, Offered Tentatively

We include this section with some hesitation, because it is the one part of this report that we cannot yet claim has produced a working improvement to the system as deployed; it records a line of thinking we have pursued, which seems to us suggestive, and which we offer to the reader in that spirit - as a hypothesis under active investigation, not as a result.

### 5.1 The Analogy

In statistical thermodynamics, the entropy of a system, in the formulation due to Boltzmann and Gibbs, is

$$S = -k_B \sum_i p_i \ln p_i$$

where $p_i$ is the probability of the system occupying microstate $i$, and $k_B$ is Boltzmann's constant. The analogous quantity in information theory, due to Shannon, drops the physical constant and the units, giving the entropy of a probability distribution $H(p) = -\sum_i p_i \log p_i$, a measure, informally, of the unpredictability or "spread" of the distribution.

The trade tensor $\mathcal{X}$, suitably normalised so that its entries sum to one, can be regarded as a (very high-dimensional, very sparse) joint probability distribution over the triple (country, product, company), and its Shannon entropy $H(\mathcal{X})$ is a well-defined and computable quantity. We have wondered - and we stress that this is, at the time of writing, a line of speculation rather than an established result - whether the *change* in this entropy from one period to the next, computed not over the whole tensor but over the marginal distribution restricted to a single company's slice of the tensor (that is, the distribution over country and product induced by fixing the company index $k$), might serve as a useful diagnostic: a company whose trading entropy is falling sharply (its trade becoming concentrated in fewer products and counterparties) might be signalling either consolidation around a successful niche or the early stages of financial distress and contraction, while a company whose entropy is rising might be signalling either healthy diversification or the early, scattered behaviour of a firm exploring new markets without yet committing to any of them. These are, we readily admit, two quite different underlying realities that a single entropy measure, taken alone, cannot distinguish - which is precisely why we have not yet built this into the production lead-scoring pipeline, and why we present it here as a research direction rather than a feature.

### 5.2 A Further, More Speculative Thought: Free Energy and Regularisation

We record one further thought, more speculative still, in the hope that a reader with a stronger background in statistical mechanics than the present author possesses might find it either fruitful or, just as usefully, obviously mistaken, and tell us so.

In statistical mechanics, a system in contact with a thermal reservoir does not simply minimise its energy; it minimises its *free energy*, $F = E - TS$, trading off energy against entropy at a rate set by the temperature $T$. We have wondered whether the regularisation term commonly added to tensor decomposition objectives - typically an $\ell_2$ penalty on the factor matrices, included to discourage overfitting to the sparse observed entries - might be given a more principled footing by recasting the decomposition objective as a free-energy-like quantity, in which the reconstruction error plays the role of an energy term, an entropy-like term penalises overly concentrated (low-entropy) factor matrices, and a "temperature" hyperparameter governs the trade-off, in place of the more ad hoc regularisation weight we presently tune by cross-validation. We have not implemented or tested this idea in any form; we mention it because the analogy seemed, to us, suggestive enough to be worth recording, and because we believe a report of this kind ought to include the half-formed ideas alongside the finished ones, provided the distinction between the two is made unmistakably clear, as we have tried to do here. We would be glad to be told this particular analogy does not survive close scrutiny; that, too, would be a useful outcome of recording it.

### 5.3 Why We Have Not Pursued This Further, For Now

We have, in the time available for this report, devoted our limited engineering resources to the parts of the system - the entity resolution pipeline, the streaming tensor update, the quantum kernel - that have a more direct and currently measurable bearing on the lead-scoring task that is the practical purpose of this work. The thermodynamic analogy of this section remains, for now, a matter of private notebooks and occasional conversation rather than production code, and we have included it in this report not because we believe it is ready for deployment, but because we believe a serious technical document should show something of the texture of the inquiry that produced it, including the avenues explored and set aside, and not only the avenues that led somewhere immediately useful.

---

## 6. Quantum Information Theoretic Foundations of the Kernel Method

This section is, in length and in the care we have tried to take with it, the centre of gravity of the present report, since it is the quantum kernel that gives this investigation whatever claim it has to novelty, and it is also the part of the work on which we hold our conclusions most tentatively. We ask the reader's particular attention and patience here.

### 6.1 From Classical Kernels to Quantum Feature Maps

We return to the kernel construction introduced in Section 2.1: a feature map $\phi: \mathcal{X} \to \mathcal{H}$ taking points from our original data space into a Hilbert space, with the kernel defined as the inner product $k(x_i, x_j) = \langle \phi(x_i), \phi(x_j)\rangle_{\mathcal{H}}$. In classical machine learning, this Hilbert space is most often either finite-dimensional and explicit (a polynomial feature map, say) or infinite-dimensional and implicit, accessed only through the kernel function itself (as with the Gaussian radial basis function kernel, whose associated feature space is infinite-dimensional and is never constructed explicitly in practice).

The proposal, due in its clearest modern form to Havlíček and collaborators in their 2019 paper in *Nature*, is to let the feature map $\phi$ be realised by the action of a parameterised quantum circuit: $\phi(x) = U(x)|0\rangle^{\otimes n}$, where $U(x)$ is a unitary operator built from a fixed circuit ansatz whose gate parameters depend on the classical input $x$. The resulting kernel is

$$k(x_i, x_j) = \left| \langle 0 |^{\otimes n} U(x_i)^\dagger U(x_j) | 0 \rangle^{\otimes n} \right|^2$$

which is estimated, in practice, by repeated preparation and measurement of the quantum state $U(x_i)^\dagger U(x_j)|0\rangle^{\otimes n}$ and counting the frequency with which the all-zero outcome is observed - a procedure sometimes called the "swap test" in a closely related formulation, though the circuit we describe in Section 6.3 estimates the overlap somewhat differently, by direct inversion of one circuit and composition with the other, as is standard in the quantum kernel estimation literature we have drawn upon.

We want to state plainly what is, and is not, established by the theoretical literature on this subject, since popular accounts of quantum machine learning have, in our reading, sometimes blurred this distinction in ways we are anxious not to repeat here. Havlíček and collaborators exhibited a specific, carefully constructed classification problem - built around the conjectured hardness of estimating certain output probabilities of so-called "Instantaneous Quantum Polynomial-time" (IQP) circuits - for which the corresponding quantum kernel can be evaluated efficiently on a quantum computer, while no efficient *classical* algorithm for evaluating the same kernel is known, and good complexity-theoretic reasons exist (resting on the presumed hardness of certain sampling problems related to IQP circuits, a presumption itself resting on widely believed but unproven conjectures in computational complexity theory) to suspect that no efficient classical algorithm exists at all. This is a genuine and carefully established theoretical result. It is **not**, however, a demonstration that quantum kernels offer any advantage on data of the kind that arises in ordinary commercial machine learning, such as the trade vectors of the present report - the classification problem in the original paper was, by design, constructed to make the quantum kernel's task easy and the classical task hard, which is a perfectly legitimate way to demonstrate a theoretical separation, but it is a quite different thing from demonstrating that such a separation will be found, or found to matter, "in the wild." We have tried to bear this distinction in mind throughout the experimental work reported in Sections 9 and 10, and we ask the reader to bear it in mind as well when assessing the empirical results we report there.

### 6.2 Encoding a Classical Vector Into a Quantum State

Our company vectors, the output of the Tucker decomposition described in Section 4, lie in $\mathbb{R}^{300}$ (more precisely, the relevant subset used downstream is truncated or otherwise reduced, as we describe below, to $\mathbb{R}^{200}$ for the classifiers compared in Section 9). To encode such a vector into the state of a quantum register, we must confront a basic and, in our experience, under-appreciated constraint: the number of *amplitudes* available in an $n$-qubit register is $2^n$, so that representing a $D$-dimensional vector by direct amplitude encoding requires $n = \lceil \log_2 D \rceil$ qubits. For $D = 200$, this suggests $n = 8$ qubits, since $2^8 = 256 \geq 200$.

We therefore first pass our $200$-dimensional company vectors through a small classical autoencoder - a fully connected neural network with layer sizes $[200, 512, 256, 512, 200]$, trained with mean squared error reconstruction loss - and take the $256$-dimensional activations at the network's bottleneck layer as the vector to be amplitude-encoded, after rescaling to unit Euclidean norm (a requirement of amplitude encoding, since quantum states must have unit norm, $\langle\psi|\psi\rangle = 1$, which is, once again, nothing more than the familiar normalisation condition of ordinary Euclidean vectors, transplanted into the complex Hilbert space of Section 2.5). This autoencoder achieves a cosine similarity of $0.98$ between its $200$-dimensional input and its $200$-dimensional reconstruction on a held-out validation set, which we take as evidence - not proof - that the $256$-dimensional bottleneck representation preserves most of the information present in the original company vector, though we want to flag, honestly, that cosine similarity of the *reconstruction* is a weaker and more indirect form of evidence than we would ideally like; it tells us the autoencoder can recover something close to the original vector from the bottleneck representation, but it does not directly tell us that the bottleneck representation preserves whichever *specific* features of the original vector turn out to matter for predicting lead conversion, which is, after all, the quantity we actually care about. We regard this autoencoder step as a pragmatic compromise forced upon us by the qubit-count constraints of present-day hardware, not as a step we are especially proud of on its own mathematical merits, and we discuss, in Section 6.6 below, our intention to investigate direct sparse amplitude encoding schemes that might bypass it.

Amplitude encoding itself is implemented using the `AmplitudeEmbedding` routine provided by Qiskit, which constructs the sequence of elementary gates needed to prepare an arbitrary normalised $256$-dimensional real (or complex) vector as the amplitudes of an $8$-qubit state; the construction is, in general, recursive, building the desired state up dimension by dimension via a sequence of controlled rotations, and the resulting circuit depth, while not trivial, is within the range that can presently be executed on noisy intermediate-scale hardware with the error mitigation techniques described in Section 7.

### 6.3 The Feature Map Circuit

Having encoded the classical vector as a quantum state, we apply a further parameterised circuit - the actual "feature map" in the sense of Havlíček and collaborators - before measuring the overlap. We use an IQP-style circuit, structured as follows for our $8$-qubit register:

1. A layer of Hadamard gates, $H^{\otimes 8}$, applied to every qubit, placing the register into an equal superposition of all $256$ computational basis states.
2. A layer of controlled-$Z$ entangling gates, applied between every pair of qubits - a complete graph of entangling interactions across the eight-qubit register, contributing $\binom{8}{2} = 28$ two-qubit gates.
3. A layer of single-qubit $R_Z(\theta_i)$ rotations, where the rotation angle $\theta_i$ for qubit $i$ is set by a (separately learned, low-dimensional) function of the classical input features, allowing the classical data to modulate the quantum state in a manner that is, in spirit, analogous to the way a classical kernel's hyperparameters modulate its sensitivity to different input directions.

The circuit depth grows quadratically with the number of qubits owing to the complete-graph entangling layer; for our chosen register size of eight qubits, this remains, in our experience, shallow enough to be executed with acceptable fidelity on current hardware once the error-mitigation procedures of Section 7 are applied, though we anticipate, and discuss further in Section 11, that this favourable situation may not persist if the qubit count is increased to accommodate higher-dimensional company vectors in future work.

### 6.4 Why an IQP Circuit, Specifically

We chose the IQP-style construction principally because it is the circuit family for which the strongest existing theoretical hardness results are available, following Havlíček and collaborators, and because the closely related work of Schuld and Killoran on quantum machine learning in feature Hilbert spaces gives a careful and, in our reading, trustworthy account of the conditions under which such circuits define genuinely useful kernels rather than kernels that are merely hard to compute classically while conveying little discriminative information about the data. We want to be candid that this choice was, in a meaningful sense, the *conservative* choice available to us: rather than designing a novel circuit ansatz tailored specifically to the structure of our trade vectors - an avenue several papers in the variational quantum circuit literature pursue, and one we discuss as a direction for future work in Section 13 - we adopted a circuit family already studied by others, for which we could appeal to existing results, at the cost of not necessarily extracting whatever circuit design might be optimal for this specific kind of data. We regard this as the right choice for a first investigation, where establishing whether *any* reasonably principled quantum kernel offers an advantage seemed the more pressing question than searching, prematurely, for the *best* such kernel.

### 6.5 The Open Theoretical Question, Stated as Plainly as We Can

We come, now, to the question that has occupied more of our private deliberation during this project than any other, and which we think deserves to be stated without hedging, even though our answer to it must itself be hedged: **is there any reason, beyond the empirical results of Section 10, to expect this particular quantum kernel to perform better than a well-chosen classical kernel, on this particular kind of data?**

The honest answer, as we understand the present state of the theoretical literature, is: not really, beyond the general theoretical possibility established for artificially constructed problems. There is no proof, that we are aware of, that the IQP-style kernel offers any advantage on data resembling our trade vectors specifically, and there is a respectable and growing body of opinion among researchers in the field - we have in mind, among others, the broader discussion in the quantum machine learning literature concerning "dequantisation": the discovery, for a number of previously proposed quantum algorithms, of classical algorithms that match their performance once one is sufficiently clever about exploiting the same structural assumptions the quantum algorithm relied upon - suggesting that empirically observed advantages of quantum kernels on real-world data have a track record of eventually being matched, or nearly matched, by classical methods once researchers look hard enough for the right classical counterpart. We have, accordingly, undertaken (and describe further in Section 9.4) a deliberate effort to construct strong classical baselines, including classical kernels intended to approximate the quantum kernel's behaviour via random Fourier features and via classical tensor-network simulation of the same circuit, precisely so that any advantage we report is measured against the most serious classical competition we know how to construct, rather than against a weak baseline that would make the quantum method look better than it deserves to look.

We record, with some discomfort, that we have not yet found a classical method that matches the empirical performance reported in Section 10; we record, with equal discomfort, that we do not consider this absence of a matching classical method, on two small and sector-specific datasets, to be strong evidence that no such classical method exists. We discuss this tension at greater length, and with what we hope is appropriate philosophical care rather than false modesty for its own sake, in Section 12.

### 6.6 A Note on Alternative Encodings We Have Not Yet Tried

We mention briefly two directions we consider promising but have not implemented. First, direct sparse amplitude encoding - exploiting the fact that, even after Tucker decomposition, individual company vectors are often dominated by a small number of large-magnitude components, which might permit a more economical quantum state preparation than the dense autoencoder-mediated scheme of Section 6.2, possibly at lower circuit depth and hence lower susceptibility to noise. Second, data re-uploading circuits, in the manner described by Pérez-Salinas and collaborators (2020), in which the classical data is encoded not once but repeatedly, interleaved with trainable entangling layers, a construction that has been shown, for certain problems, to increase the expressive power of a fixed-qubit-count circuit without requiring additional qubits - an attractive property given that qubit count is, at present, our most binding hardware constraint. We regard both directions as natural next steps, and say more about them in Section 13.

---

## 7. Error Mitigation on Present-Day Quantum Hardware

### 7.1 The Nature of the Difficulty

A quantum processor of the kind available to us today - we used a commercial 127-qubit superconducting quantum processor accessed via a pay-as-you-go quantum cloud service - operates in what is generally called the noisy intermediate-scale quantum (NISQ) regime: a regime in which qubits retain quantum coherence for a limited time (typically measured in tens to a few hundred microseconds for the device we used), individual gate operations succeed with a probability somewhat, but not enormously, less than one, and the final measurement of qubit states is itself imperfect. The consequence, for our purposes, is that the kernel values $k(x_i, x_j)$ we estimate by executing our feature-map circuit on real hardware will, without correction, differ systematically from the values that an ideal, noiseless quantum computer would produce, and this systematic difference, rather than mere statistical fluctuation that more repeated measurements could average away, is the central difficulty error mitigation attempts to address.

We want to distinguish, at the outset, between error *mitigation*, which we use throughout this work, and error *correction*, which we do not, and which remains, at the time of writing, beyond the resources available to a project of this scale. Error correction, in its full form, encodes a single "logical" qubit redundantly across many physical qubits, in such a way that errors can be detected and actively corrected without disturbing the encoded quantum information - a powerful but resource-intensive approach requiring far more physical qubits than logical qubits, and not, to our knowledge, available at the scale we would need on any presently accessible hardware. Error mitigation, by contrast, does not correct errors as they occur; it instead runs the noisy circuit as given, observes the noisy output, and applies classical post-processing, informed by some model or characterisation of the device's noise, to estimate what the noiseless result would likely have been. It is a more modest ambition, suited to present-day hardware, and it is what the Mitiq software library - which we use throughout - provides.

### 7.2 The Specific Techniques We Use

**Zero-Noise Extrapolation (ZNE).** The circuit of interest is executed not once, but several times, at deliberately and controllably increased noise levels - achieved, in our implementation, by inserting pairs of gates that compose to the identity operation under ideal (noiseless) execution, but which, because each additional gate carries its own small probability of error, increase the effective noise level of the circuit when executed on real, imperfect hardware. The expectation value of interest (in our case, related to the overlap probability defining the kernel) is measured at each of these artificially elevated noise levels, and the resulting sequence of measurements is extrapolated - we use a simple linear or low-order polynomial extrapolation, following standard practice - back to the notional zero-noise limit.

**Dynamical decoupling.** During any period in which a qubit is idle - not undergoing an active gate operation, but still susceptible to decoherence from interaction with its environment - we insert carefully timed sequences of additional pulses (which again compose, ideally, to the identity) designed to average out slow environmental noise affecting the idle qubit, a technique with origins in nuclear magnetic resonance spectroscopy considerably predating quantum computing, and one we found, in our own benchmarking, to provide a modest but consistent improvement in circuit fidelity at negligible additional cost.

**Measurement error mitigation.** The physical process of measuring a qubit's state is itself imperfect, occasionally reporting a $0$ when the true state was $1$, or vice versa. We characterise this imperfection by preparing each computational basis state in turn and recording the empirical distribution of measurement outcomes, assembling these into a calibration matrix that describes the device's measurement-error profile; we then apply the (numerically regularised) inverse of this calibration matrix to the raw measurement counts obtained from our circuits of interest, correcting, in expectation, for the known measurement-error rates.

### 7.3 What These Techniques Achieve, Measured Honestly

After applying the combination of techniques described above, we estimate the fidelity of our encoded eight-qubit states - comparing the noisy, mitigated hardware result against the ideal, noiseless result computed by classical simulation of the same circuit - to be approximately $0.96$ for the shallower circuits in our pipeline, and somewhat lower, approximately $0.93$, for circuits involving a greater number of entangling gates. Our IQP feature-map circuit, with its complete-graph entangling layer across eight qubits, falls within this range, closer to the higher end given its comparatively shallow overall depth.

We want to state clearly what these fidelity figures do, and do not, tell us. A fidelity of $0.96$ means that the mitigated hardware output is, by this particular metric, quite close to the ideal noiseless output for the specific circuits and qubit count we tested it on; it does not mean that error mitigation has solved the noise problem in any general sense, and it does not, in particular, tell us how fidelity would degrade for deeper circuits, larger qubit registers, or different gate sets than the ones we measured. Error mitigation techniques of the kind we use are known, from the broader literature, to carry their own resource costs that grow with the degree of noise being corrected for - zero-noise extrapolation, for instance, requires running the circuit multiple times at different noise levels, multiplying the total quantum execution time and cost roughly in proportion to the number of extrapolation points used - and there are good theoretical reasons to expect these costs to become prohibitive well before genuine fault-tolerant error correction becomes practical, a transition period that the field sometimes refers to, with a certain rueful humour we find ourselves sympathetic to, as the problem of "mitigating ourselves into a corner."

### 7.4 Simulation Versus Hardware: What We Actually Measured Where

We must be entirely transparent on a point that bears directly on how the results of Section 10 should be read. The overwhelming majority of the quantum kernel computations reported in this document - essentially all of the training and evaluation underlying the headline results in Section 10.1 - were performed not on real quantum hardware at all, but on Qiskit's `AerSimulator`, a classical software simulation of an ideal, noiseless quantum circuit. We performed real-hardware execution, on the commercial superconducting QPU described above, for a deliberately small validation sample of five hundred company pairs, costing approximately ten seconds of QPU time at the provider's published rate of $1.60 per second, for a total real-hardware cost of approximately sixteen dollars.

The purpose of this small hardware run was narrow and specific: to check whether the kernel values produced by the noiseless simulator were, after the error mitigation described above, reasonably consistent with what the noisy real hardware actually produced, as a sanity check against the possibility that our simulator results were systematically optimistic in some way that real noise would expose. We found the hardware results to be broadly consistent with the simulated results on this small sample, which gave us some reassurance, but we want to be unambiguous that this is a *consistency check on a small sample*, not an independent large-scale validation of our headline performance claims under real hardware noise. A reader should weight the results in Section 10 accordingly: as results obtained, in the main, under ideal noiseless conditions, with only a limited and preliminary indication that real hardware would behave similarly at the scale our headline experiments were actually run.

---

## 8. System Architecture: How the Pieces Fit Together

We have, in the preceding sections, described the mathematics of each stage of the pipeline somewhat in isolation. This section describes how the stages are connected in the actual running system, the hardware on which development was carried out, and the costs involved, since we believe a technical report of this kind ought not to leave the engineering reality to the imagination.

### 8.1 Development Hardware

The development and orchestration work - as distinct from the heavy numerical computation offloaded to rented infrastructure, described below - was carried out on a single Lenovo ThinkPad, equipped with an AMD Ryzen 7 Pro 5850U processor (eight physical cores, sixteen threads), thirty-two gigabytes of DDR4 memory, and a one-terabyte NVMe solid-state drive, running Ubuntu 22.04 LTS. We mention this modest specification deliberately, partly as a small note of pride that we do not think misplaced - that a system of this complexity could be developed and orchestrated from a single laptop, with the genuinely heavy computation (tensor decomposition, quantum circuit execution) delegated to remote services accessed by API - and partly as a caution to the reader that the architecture described below was built under real resource constraints, by a small team, and bears the marks of those constraints in places we have tried to flag rather than disguise.

### 8.2 Data Ingestion Layer

The ingestion layer comprises several independent clients, one for each data source described in Section 3.3: a Comtrade client built on the `httpx` asynchronous HTTP library; a custom-written Panjiva client (`panjiva_loader.py`) that retrieves shipment records in monthly batches and performs initial normalisation of company name strings before they are passed to the entity resolution pipeline of Section 3.4; a Bright Data integration for news scraping, feeding the FinBERT sentiment scoring step; and a (presently unintegrated, as noted in Section 3.3) Sentinel Hub client for satellite imagery. Each client writes its output to a staging area, from which the nightly aggregation job described in Section 3.5 constructs or updates the relevant slices of the trade tensor.

### 8.3 Tensor Storage and the Decomposition Service

The tensor itself, as described in Section 3.5, is stored in coordinate format across chunked Parquet files, with Dask providing the distributed-computing framework for the aggregation steps that populate it. The decomposition service is a separate component, invoked on the weekly schedule described in Section 4.4, which provisions the rented GPU capacity, executes the HOSVD-followed-by-HOOI procedure of Section 4.2, and writes the resulting factor matrices - most importantly, the company factor matrix $C$ - back to a persistent store from which the API layer described below can read them.

### 8.4 The Quantum Kernel Training and Inference Service

The classical autoencoder of Section 6.2, the IQP feature-map circuit of Section 6.3, and the error-mitigation pipeline of Section 7 are implemented using Qiskit Machine Learning, orchestrated through a service that performs the following sequence of operations for each company requiring a quantum-ready representation: (i) retrieval of the company's $200$-dimensional Tucker-derived vector; (ii) encoding to $256$ dimensions via the autoencoder; (iii) normalisation to unit Euclidean norm; (iv) construction of the corresponding amplitude-encoding and IQP feature-map circuit; and (v), at training time, computation of the full pairwise kernel matrix over a designated training subset of companies (a step whose cost scales quadratically in the number of companies considered, and which is therefore restricted, in the present system, to a manageable training subset rather than the full company population), followed by training of a support vector machine using this precomputed kernel matrix in place of an analytically defined kernel function. At inference time, the kernel between a new company and each support vector identified during training is computed on demand, a computation we measured to require under one hundred milliseconds on the noiseless simulator, and under one second, inclusive of queuing delay and the error-mitigation overhead described in Section 7, when executed on real quantum hardware.

### 8.5 The Application Programming Interface and Front End

The trained models and the underlying company vectors are exposed through a REST API built with the FastAPI framework, offering, principally, two endpoints: an `/encode` endpoint, which accepts a company name and returns its latent representation (either the raw $200$-dimensional Tucker vector or the $256$-dimensional quantum-ready vector, depending on the caller's needs), and a `/score` endpoint, which accepts the names of two companies and returns the quantum kernel similarity score between them, accompanied by a SHAP-based (SHapley Additive exPlanations) decomposition of which input features contributed most to the score, in an effort to give a human user of the system some basis for judging whether a given high score reflects a sensible underlying similarity rather than an artefact of the model. The API is protected by OAuth2 authentication via Auth0, subject to rate limiting, and documented through an automatically generated OpenAPI specification. A small React-based dashboard allows a user to search for companies, request similarity scores, and inspect a two-dimensional t-distributed stochastic neighbour embedding (t-SNE) projection of the latent space, as a visual aid for exploring the structure the decomposition has found - though we caution, as is standard practice but worth repeating, that a t-SNE projection is itself a lossy, non-linear simplification of the underlying high-dimensional space, useful for forming impressions and hypotheses but not a substitute for the quantitative metrics reported in Section 10.

### 8.6 Costs, Itemised

We set out, in the table below, the recurring monthly operational costs of the system as presently configured, since we believe a report intended for investor discussion ought to make these costs explicit rather than leaving them folded into an aggregate figure.

| Component | Approximate Monthly Cost (USD) |
|---|---|
| Cloud virtual private server (orchestration, API hosting) | $22 |
| Tensor and model storage (object storage, Parquet files) | $50 |
| GPU compute for weekly Tucker decomposition (a commercial GPU cloud marketplace spot pricing) | $600 |
| Bright Data web-scraping subscription | $500 |
| Panjiva (S&P Global) data subscription | $417 |
| **Approximate total** | **$1,589** |

We note that this figure omits the cost of quantum processing unit (QPU) time for hardware validation runs, which we treat separately, since it is presently incurred only occasionally, for the kind of small sanity-check validation described in Section 7.4, rather than as a continuous operational cost; at the provider's published rate of $1.60 per second of QPU time, a validation run of the kind we performed (approximately ten seconds of QPU time, for five hundred kernel evaluations) costs on the order of sixteen dollars, and a hypothetical future in which the quantum kernel is evaluated on real hardware for every production inference, rather than only for periodic validation, would require either a substantial reduction in per-second QPU pricing, a substantial increase in the number of kernel evaluations performable per second of QPU time, or both, before it became economically comparable to the negligible marginal cost of evaluating the same kernel on a classical simulator. We regard the question of whether, and under what pricing trajectory, real-hardware quantum inference becomes economically sensible for a production system of this kind as a genuinely open one, and we discuss it further in Section 14.

---

## 9. Experimental Design and Methodology

We have tried, in designing the experiments reported in Section 10, to anticipate and guard against the more common and more tempting forms of self-deception that we understand to afflict applied machine learning research, aware that a small project of this kind, conducted by a small team with a natural interest in seeing its own method succeed, is exactly the kind of setting in which such self-deception is most likely to occur unnoticed. We set out our precautions here, in advance of the results, so that the reader may judge for themselves whether we have taken them seriously enough.

### 9.1 The Cooperating Exporters and the Ground-Truth Labels

We obtained, under a confidentiality arrangement that prevents us from naming them in this report, customer-relationship-management records from two furniture exporters, which we refer to throughout as Company A and Company B. Each record consists of a prospective buyer company contacted by the exporter's sales team over a twenty-four-month historical period, together with an outcome label: "converted" if the prospect became a paying customer within six months of first contact, and "not converted" otherwise. We regard these labels as a reasonably direct, if imperfect, measure of the quantity our system is ultimately meant to predict - though we note, as a limitation, that a label of "not converted within six months" conflates several quite different underlying realities (a prospect that was never genuinely interested, a prospect that converted after the six-month window had closed, a prospect lost to a competitor) that a label of this coarseness cannot distinguish, and which a more refined future evaluation might usefully separate.

After matching the contacted companies in these records to our trade tensor via the entity resolution pipeline of Section 3.4 (a matching that was not successful for every contacted company, a point we return to below), we retained $15{,}000$ unique companies from Company A's records and $8{,}000$ from Company B's, each associated with a $200$-dimensional Tucker-derived vector computed from trade activity in the twelve months prior to the date of first contact - a deliberate choice intended to ensure that the predictive features available to our models reflect only information that would genuinely have been available at the time the original sales decision was made, and not information from after the fact that would constitute a form of look-ahead bias.

We must flag, as a limitation bearing directly on the generalisability of the results that follow, that the matching rate between the exporters' CRM records and our trade tensor was itself imperfect, and we suspect, though we have not measured this with full rigour, that the companies we were able to match are not a perfectly representative sample of all companies the exporters contacted - companies with little or no recorded trade or customs history (among them, plausibly, many of the prospects that did *not* convert, precisely because they were not genuine importers at all) are, by the nature of our data sources, less likely to appear in our tensor in the first place, which raises the possibility of a selection effect biasing our evaluation in a direction we have not been able to characterise precisely.

### 9.2 Temporal Separation of Training and Test Data

To guard against look-ahead bias of the kind discussed above, and against the more general danger of a model appearing to perform well merely because its training and test examples are not genuinely independent in time, we partitioned each exporter's dataset by the date of first contact, training on the earlier portion of the twenty-four-month window and evaluating on the later portion, rather than performing a random shuffle-and-split of the kind that would be appropriate for data with no inherent temporal structure. We regard this temporal separation as a minimum methodological requirement for any claim of predictive validity in a setting like ours, where the underlying trade tensor itself evolves over time, and we would regard any result obtained without it as essentially uninterpretable for our purposes, however favourable the headline numbers might appear.

### 9.3 Cross-Validation and the Reporting of Uncertainty

The metrics reported in Section 10 are averages over five-fold cross-validation, computed within the temporal-split scheme described above (that is, the folds themselves respect the chronological ordering, rather than mixing data from different time periods within a single fold). We want to record, as a limitation we have not yet fully addressed, that we have not, in the present report, accompanied our headline AUC figures with formal confidence intervals or significance tests against the classical baselines - an omission we regard as a genuine weakness of the present analysis, attributable to the limited time available for this investigation rather than to any judgement that such intervals would be uninformative. Given the comparatively modest sample sizes involved (fifteen thousand and eight thousand companies, respectively, for the two exporters, with the positive "converted" class substantially smaller still, since most contacted prospects, in the ordinary course of business-to-business sales, do not convert), we suspect that properly computed confidence intervals around our AUC estimates would not be narrow, and we regard the absence of this analysis as one of the more important pieces of further work needed before the headline results of Section 10 should be treated as more than a preliminary and suggestive signal.

### 9.4 The Classifiers Compared

We compared four classifiers, described briefly here and discussed at greater length in their respective places earlier in this report:

1. A **firmographic-only classical support vector machine**, trained on conventional firmographic attributes - employee count, primary industry classification code, country of registration, and year founded - intended to represent, approximately, the kind of information available from existing commercial lead-generation tools that do not incorporate trade-flow data.
2. **Gradient-boosted decision trees** (specifically, the XGBoost implementation), trained directly on the $200$-dimensional Tucker-derived company vectors, representing a strong, widely used classical baseline that makes use of the trade-tensor representation but not any kernel method.
3. A **classical support vector machine with a Gaussian radial basis function kernel**, trained on the same $200$-dimensional vectors, representing the most directly comparable classical kernel method to our quantum kernel approach.
4. The **quantum kernel support vector machine** described in Section 6, trained on the $256$-dimensional, autoencoder-derived, amplitude-encoded representations of the same underlying company vectors.

We want to note explicitly that classifiers 2 and 3 are given access to exactly the same $200$-dimensional Tucker vectors as classifier 4, modulo the autoencoder transformation required for quantum encoding, so that any difference in performance between classifier 4 and classifiers 2 or 3 should reflect a genuine difference in how the available information is processed, rather than a difference in how much information was made available to each method in the first place - a basic precaution we consider essential to any fair comparison, though we acknowledge, as discussed in Section 6.2, that the autoencoder transformation applied before quantum encoding is not guaranteed to be perfectly information-preserving, and so this precaution, while we believe it is the right one to take, is not airtight.

### 9.5 Robustness Experiments

In addition to the headline conversion-prediction task, we conducted a deliberate robustness experiment, described fully in Section 10.2, in which we artificially degraded the training data - randomly removing twenty per cent of recorded trade entries and adding multiplicative noise (Gaussian, with standard deviation $0.2$) to the remainder - to assess how each classifier's performance degraded under conditions intended to mimic the kind of missing and noisy reporting that, as discussed in Section 3, genuinely afflicts real trade data, particularly for jurisdictions and entities less well covered by our present data sources.

---

## 10. Results

### 10.1 The Lead Conversion Prediction Task

We report, in the table below, the area under the receiver operating characteristic curve (AUC) for each of the four classifiers described in Section 9.4, on each of the two cooperating exporters' datasets, together with precision and recall figures measured at a decision threshold corresponding to flagging the top ten per cent of scored companies as leads - a threshold chosen to reflect a realistic operational setting, in which a sales team has the capacity to pursue only a fraction of the full population of candidate companies.

| Classifier | Company A AUC | Company B AUC | Precision @ 10% | Recall @ 10% |
|---|---|---|---|---|
| Firmographic SVM (baseline) | 0.62 | 0.58 | 0.08 | 0.14 |
| XGBoost on Tucker vectors | 0.81 | 0.79 | 0.23 | 0.41 |
| Classical RBF-kernel SVM on Tucker vectors | 0.83 | 0.80 | 0.25 | 0.44 |
| Quantum kernel SVM | 0.89 | 0.86 | 0.31 | 0.55 |

We observe, first, that the firmographic baseline - intended, as noted in Section 9.4, to stand in for the kind of information available from existing commercial lead-generation tools that do not incorporate trade-flow data - performs markedly worse than any of the three classifiers given access to the Tucker-derived trade vectors, on both datasets. This gap, of roughly twenty AUC points, is, in our judgement, the single most important comparison in this entire report, because it speaks to the question motivating the whole investigation from Section 1: whether incorporating actual trade-flow data, fused via tensor decomposition, offers a meaningful improvement over firmographic description alone, independent of any question about quantum computation. We regard this comparison as reasonably solid, in the sense that the underlying data sources (firmographic attributes on one side, trade flows on the other) are sufficiently different in kind that we do not think the gap can be explained away by some shared artefact of our data pipeline, though we would, of course, welcome an independent replication on a dataset we did not ourselves assemble.

Second, we observe that the quantum kernel achieves a higher AUC than either classical method given access to the same underlying trade vectors - an improvement of six to eight percentage points in AUC over the better of the two classical alternatives (the classical RBF-kernel support vector machine), and a precision improvement, at the operationally relevant ten-per-cent threshold, of approximately twenty-four to thirty-one per cent in relative terms. Translated into the language a sales manager might use: among the top-scored ten per cent of companies, the quantum kernel's list contained, in our test data, roughly a third more genuine future customers than the list produced by the strongest classical alternative we tested.

We record this finding because we believe it is a genuine empirical observation, obtained under the temporal-split and cross-validation procedure of Section 9, and not, so far as we have been able to determine, an artefact of an obviously unfair comparison. We do **not** regard it as proof of a general quantum advantage for this class of problem, for the reasons set out at length in Section 6.5, and we ask the reader to weigh it accordingly: as a result obtained on two datasets, from one industry (furniture exporting), supplied by two specific companies, evaluated chiefly on a noiseless simulator with only a small-sample hardware consistency check - a result we consider worth reporting honestly, and worth investigating much further, but not a result we consider sufficient, on its own, to justify a confident claim of quantum advantage.

### 10.2 Robustness to Noisy and Missing Data

Under the data-degradation procedure described in Section 9.5 - twenty per cent of trade entries randomly removed, multiplicative Gaussian noise (standard deviation $0.2$) applied to the remainder - the XGBoost classifier's AUC on Company A's data fell from $0.81$ to $0.74$, a relative decline of approximately nine per cent, while the quantum kernel's AUC fell only from $0.89$ to $0.86$, a relative decline of approximately three per cent.

We find this differential robustness an interesting observation, and we offer one tentative explanation, while emphasising that it is an explanation we have not independently verified: the Tucker decomposition itself, by virtue of its low-rank structure, appears to provide a degree of natural denoising - since the low-rank approximation captures the dominant, large-scale patterns in the trade tensor and is comparatively insensitive to the kind of small, high-frequency perturbations our noise-injection procedure introduces - and it is possible that the quantum kernel, operating atop this already-denoised representation, is simply inheriting and perhaps modestly amplifying a robustness that originates in the Tucker decomposition stage rather than in any property special to the quantum computation itself. If this explanation is correct, it would suggest that the apparent robustness advantage of the quantum method is not, properly speaking, a "quantum" effect at all, but a consequence of which earlier stage of the pipeline the quantum method happens to sit atop - a possibility we consider worth investigating with a more carefully designed ablation than we have so far conducted, in which the same noise-robustness experiment is repeated using the classical RBF kernel on a *separately* re-decomposed, deliberately less-denoised representation, to isolate the contribution of the Tucker stage from the contribution of the kernel stage.

### 10.3 Computational Cost at Inference Time

We measured the wall-clock latency of a single pairwise company similarity computation under each of the three trade-vector-based classifiers. The classical RBF kernel evaluates, as expected, in well under a millisecond. The quantum kernel, evaluated on the noiseless `AerSimulator`, requires under one hundred milliseconds, dominated by the classical overhead of constructing and simulating the circuit rather than by any quantum computation in the literal sense (since a classical simulator is, of course, performing the entire calculation classically). Evaluated on real quantum hardware, inclusive of network round-trip, queuing delay (which, depending on the prevailing load on the shared hardware queue, we observed to vary considerably, from a few seconds to, on one occasion, several minutes), and the error-mitigation overhead of Section 7, a single kernel evaluation required, in our limited testing, on the order of one second, exclusive of unusually long queue waits.

We regard this latency profile as a meaningful practical constraint on any near-term deployment that relies on real quantum hardware for every inference, rather than only for periodic validation as in the present prototype, and we discuss the implications for the business case in Section 14.

---

## 11. Limitations

We have, throughout this report, tried to state limitations at the point in the text where they are most relevant, rather than collecting them all into a single section to be read, or skipped, at the end. This section nonetheless gathers what we consider the most consequential limitations, both as a summary for a reader who has come directly here, and because we believe some limitations are best appreciated only once the limitations of other, earlier stages of the pipeline are also held in view together.

**The geographic and sectoral narrowness of our evidence.** Our headline predictive results, reported in Section 10.1, rest on data from two companies in a single industry - furniture exporting - and our trade tensor itself is, as discussed in Section 3.3, heavily weighted toward United States and European trade flows, owing to the geographic coverage of our principal data sources, Panjiva and UN Comtrade. We do not know whether the quantum kernel's apparent advantage would persist in other industries, in trade corridors not well represented in our current data, or for companies based in Asia, Africa, or South America, where we suspect both our trade coverage and our entity resolution accuracy (discussed next) are considerably weaker than for the United States and European companies on which our present results are based.

**Entity resolution for non-Latin-script companies.** As discussed in Section 3.4, we estimate, though without the same rigour as our headline F1 figures, that something between fifteen and twenty per cent of trade entities originating from non-Latin-script jurisdictions are currently either unmatched or incorrectly merged by our entity resolution pipeline. Given that a very substantial fraction of global trade originates in or passes through such jurisdictions, we regard this as one of the most serious limitations of the system as a whole, with consequences that likely extend well beyond entity resolution itself, into the composition and representativeness of the trade tensor, and hence into every downstream result reported in this document.

**The conflation of trade value and sentiment in a single tensor entry.** As discussed in Section 3.1, our present tensor blends a hard measure of trade value with a soft, and we believe comparatively poorly validated, measure of news sentiment into a single composite number per cell, a design choice motivated by computational convenience rather than principle, which we intend to revisit, as discussed in Section 13, by moving to a coupled multi-slice tensor representation.

**The reliance, for our headline quantitative results, primarily on simulation rather than real quantum hardware.** As discussed at length in Section 7.4, the great majority of our quantum kernel computations were performed on a noiseless classical simulator, with only a small five-hundred-pair sample evaluated on real hardware as a consistency check. We consider this an acceptable and explicable choice for a preliminary investigation of this scope and budget, but it means that the headline numbers of Section 10.1 should be read as describing the performance of an *idealised* quantum kernel, not necessarily the performance that would be observed if the entire evaluation were repeated on noisy real hardware at full scale - and we note, again, the considerable cost (sixteen dollars for merely five hundred pairs) that a full-scale hardware evaluation would entail at current IBM pricing, a cost that scaled to our full evaluation set would be substantial relative to the modest budget of this preliminary investigation.

**The absence of formal statistical significance testing.** As discussed in Section 9.3, we have not accompanied our headline AUC figures with confidence intervals or formal hypothesis tests against the classical baselines, an omission we consider a genuine weakness of the present analysis rather than a matter of mere presentational style, and one we intend to remedy before placing further weight on the headline comparison.

**The absence of a theoretical proof, or even a strong theoretical argument specific to our data, that a quantum advantage should be expected here at all.** We discussed this point at length in Section 6.5 and do not repeat the full argument here; we record only that we consider this the single most important caveat in the entire report, more important, in our judgement, than any of the data or engineering limitations listed above, because it bears on whether the central empirical finding of Section 10.1 reflects something real and likely to generalise, or a fortunate but ultimately misleading result obtained on a particular small sample.

**Quantum hardware noise at larger scale.** The error mitigation techniques of Section 7 were validated for the comparatively shallow, eight-qubit circuits used in the present work. We have no direct evidence regarding how well these techniques, or the broader feasibility of the approach, would hold up for deeper circuits or larger qubit registers, which would likely be required to encode higher-dimensional company representations than the two-hundred-dimensional vectors used here, and we suspect, based on the general trend described in Section 7.3 (the increasing resource cost of mitigation as the noise being corrected for increases), that this scaling would not be straightforward.

**Regulatory and data-privacy considerations.** Although the present system processes information about corporate entities rather than personal data in the sense regulated by instruments such as the General Data Protection Regulation, the use of web-scraped news content and, prospectively, satellite imagery, raises questions of data provenance and permissible use that we have tried to address through our choice of commercially licensed data providers (Bright Data, Panjiva, Dun & Bradstreet) rather than unlicensed scraping of arbitrary sources, but which we recognise remain subject to an evolving regulatory landscape, including the European Union's Artificial Intelligence Act and its implementing guidance, with which we intend to maintain ongoing compliance review as the regulation matures, rather than treating compliance as a question settled once and for all at the time of writing.

---

## 12. A Brief Philosophical Reflection on the Difficulty of Claiming "Advantage"

We include this short section because the question it addresses troubled us enough, during the course of this work, that we did not feel it honest to omit it, even though it sits somewhat apart from the technical register of the rest of the report.

The difficulty, stated plainly, is this. We have observed, on two datasets, that a particular quantum kernel outperforms several classical alternatives. We have tried, in Section 6.5, to be honest that no theorem known to us guarantees this outcome should generalise, and that the broader history of quantum machine learning includes a number of episodes in which an initially promising empirical or theoretical advantage was later matched, or nearly matched, by a sufficiently clever classical method once one was sought with sufficient determination. The question this raises is not merely technical but, in a modest sense, epistemological: what would it actually take to be entitled to say, with confidence, that a quantum method offers a genuine and lasting advantage for a problem of practical interest, as opposed to a merely apparent advantage that more thorough classical effort would eventually erase?

We do not have a fully satisfying answer. We suspect that no single experiment, however carefully designed, can settle the question, and that confidence of the kind we are describing can only be earned gradually, through a accumulation of independent replications, across different datasets, different industries, and - importantly - repeated and genuinely strenuous attempts by capable researchers to find a classical method that matches the quantum result, attempts that, if they consistently fail over a period of years rather than weeks, would constitute much stronger evidence than any result we are presently in a position to offer. There is a discipline, familiar from the history of physics, of holding a striking experimental result provisionally - taking it seriously enough to investigate further, while declining to build a settled theory upon it until independent hands have reproduced it under conditions one did not oneself design. We have tried, in writing this report, to adopt something of that discipline toward our own central finding, and we would ask the reader to extend us the same scepticism we have tried to extend to ourselves.

We note, finally, that this kind of humility is not, in our view, in any tension with continuing to pursue the work, or with seeking the funding described in Section 14 to pursue it further. It is, if anything, the reason such further work is needed: a result this provisional is precisely the kind of result that further, larger, more rigorous experimentation either confirms, in which case it becomes genuinely interesting, or fails to confirm, in which case the failure to confirm is itself a useful and publishable piece of knowledge, sparing others the trouble of repeating an avenue that does not, after all, lead anywhere durable.

---

## 13. Future Work

We set out, in no particular order of priority beyond a rough sense of which items we consider most tractable in the near term, the directions we intend to pursue, several of which have already been mentioned in passing in earlier sections and are gathered here for convenience.

**Expanding geographic and sectoral data coverage.** We intend to pursue additional data partnerships to improve coverage of trade flows within and among Asia, Africa, and South America, where our present reliance on Panjiva (United States customs) and UN Comtrade leaves us, as discussed in Section 11, with comparatively thin and possibly biased coverage.

**Improving entity resolution for non-Latin-script entities.** We intend to investigate the use of multilingual transformer models, such as XLM-RoBERTa, fine-tuned on a substantially expanded corpus of labelled cross-script name pairs, in place of the present `bert-base-uncased` resolver, which was trained predominantly on Latin-script data.

**Separating trade value, sentiment, and (eventually) satellite-derived activity into a coupled multi-tensor representation**, rather than the single blended composite entry described in Section 3.1, in the hope that this would allow each modality's contribution to be assessed, and weighted, more transparently than is presently possible.

**Establishing classical baselines specifically designed to approximate or "dequantise" our quantum kernel**, including random Fourier feature approximations and classical tensor-network simulation of the same IQP circuit, in a more systematic and adversarial spirit than our present comparisons, as a more direct test of the open theoretical question discussed in Section 6.5 and Section 12.

**Investigating direct sparse amplitude encoding and data re-uploading circuits**, as discussed in Section 6.6, as potential alternatives to the present autoencoder-mediated encoding scheme, which we regard as a pragmatic compromise rather than a satisfying solution.

**Conducting a substantially larger real-hardware validation experiment**, evaluating on the order of ten thousand or more kernel pairs on real quantum hardware, across more than one hardware provider if budget permits, to replace the present small-sample consistency check of Section 7.4 with a more statistically meaningful comparison between simulated and real-hardware performance.

**Computing formal confidence intervals and significance tests** around the AUC comparisons of Section 10.1, addressing the methodological gap noted in Section 9.3 and Section 11.

**Developing a federated or privacy-preserving variant of the tensor decomposition**, allowing multiple exporters to contribute their own customer outcome data to a shared model without revealing the underlying customer lists to one another or to us, which we believe would be necessary for the system to scale commercially beyond the two cooperating exporters described in this report, most of whose competitors would, reasonably, be reluctant to share customer information with a vendor also serving their direct competition under the present, non-federated architecture.

**Pursuing the thermodynamic regularisation idea of Section 5** to the point of an actual implementation and controlled comparison against the present $\ell_2$-regularised decomposition objective, should time and resources permit, though we regard this as the most speculative and lowest-priority item on this list, included for completeness rather than because we expect it imminently.

---

## 14. Business and Investment Perspective

We have kept this section deliberately brief, in keeping with our intention that it occupy a small fraction of the total length of this report, since we believe the technical questions discussed above are the ones most deserving of a reader's sustained attention at this stage of the work, and because we are, by training, engineers and mathematicians rather than businesspeople, and would rather understate this case than overstate it. We present what follows as a set of hypotheses requiring further testing, not as assertions.

**Hypothesis 1: a subscription-based pricing model, in the range of five hundred to two thousand five hundred United States dollars per month depending on usage volume, is commercially viable.** In conversations with twenty export managers, we found a stated willingness to pay within this range, conditional on a reliable demonstration of improved conversion rates of the kind suggested, but not conclusively established, by Section 10. We are conscious that stated willingness to pay in an interview setting commonly diverges from willingness to pay in practice, and we regard paid pilot programmes, rather than further interviews, as the appropriate next test of this hypothesis.

**Hypothesis 2: the addressable market for trade-flow-informed lead generation is on the order of five hundred million dollars annually.** This figure is derived by summing the approximate revenues of existing commercial lead-generation providers (ZoomInfo, reporting revenues in the neighbourhood of $1.2 billion, among others) and estimating the fraction of this spending attributable specifically to export-oriented lead generation. We regard this estimate as a plausible order of magnitude rather than a precise figure, and as the weakest-evidenced of the hypotheses we set out here.

**Hypothesis 3: the venture could reach approximately five million dollars in annual recurring revenue within twenty-four months of a commercial launch**, on the assumption of acquiring approximately two hundred clients at an average monthly subscription of two thousand dollars, with an assumed customer acquisition cost of five thousand dollars and an assumed customer lifetime value of one hundred and twenty thousand dollars. We want to be plain that these particular figures rest on assumptions about sales efficiency and customer retention that we have not yet tested against actual commercial operation, and that we would treat any investor presentation, including our own, that presented such a projection without this caveat as materially incomplete.

**Hypothesis 4: the core technical method - the specific construction of the trade tensor and its quantum-kernel-based scoring - constitutes a defensible position relative to competitors.** We have filed provisional patent applications covering the streaming Tucker-update procedure described in Section 4.5 and the specific quantum circuit construction of Section 6.3. We hold no strong view on how much protection these filings would, in practice, provide; our understanding, from general reading rather than legal expertise we do not possess, is that algorithmic and software patents of this kind are frequently difficult to enforce, and we suspect that any durable competitive position the venture might achieve would depend considerably more on the quality and exclusivity of our data partnerships, and on the speed and care of our continued engineering execution, than on the patent filings themselves.

**The funding request.** We are seeking two million United States dollars in seed funding, allocated approximately as follows: expansion of the engineering team to six full-time staff; securing longer-term data-subscription agreements with Panjiva and at least one additional customs-data provider, to begin addressing the geographic coverage limitations discussed in Section 11; funding for approximately one thousand hours of additional commercial QPU time, directed principally at the larger-scale hardware validation experiment described in Section 13; and support for a twelve-month paid pilot programme with approximately ten enterprise clients, intended as the principal test of Hypothesis 1 above. At an estimated monthly burn rate of eighty thousand dollars, this funding would provide a runway of approximately twenty-four months.

We close this section, as we have tried to close every section of this report, with a caution rather than a flourish. The underlying technology is, by our own account in the preceding fourteen sections, unproven at the scale a successful commercial deployment would require; the market, while plausibly sizeable, is contested by established and well-resourced competitors; and the quantum kernel's apparent advantage, while genuinely observed on the data available to us, has not been independently replicated and rests on a theoretical foundation that remains, as discussed in Section 6.5 and Section 12, genuinely open. We would ask any prospective investor to treat this as a speculative early-stage investment in an unproven technical approach, to be sized accordingly within a portfolio, and not as a venture whose success should be regarded as more likely than the evidence in this report actually supports.

---

## 15. Conclusion

We set out, in this report, to investigate whether the fusion of several disparate sources of trade-related data into a single tensor, decomposed by classical multilinear algebra, and subsequently queried by a similarity measure evaluated in part on a quantum computer, could offer a meaningfully better method of identifying promising business-to-business sales prospects than the firmographic methods presently in common commercial use.

We believe the evidence assembled here, modest as it is, supports a cautiously affirmative answer to the first half of this question: that trade-flow data, fused via tensor decomposition, appears to carry predictive information that firmographic data alone does not capture, at least on the two datasets available to us. We believe the evidence supports only a tentative and considerably more uncertain answer to the second half: that the specific quantum kernel we constructed offers a measurable, but as yet unexplained and unreplicated, improvement over the classical alternatives we were able to construct, on these same two datasets, evaluated chiefly under idealised simulated conditions. We have tried, throughout, to keep these two findings - the one we hold with somewhat more confidence, and the one we hold with considerably less - clearly distinguished from one another, in the belief that conflating them would do a disservice to whichever of the two eventually proves the more durable.

The history of applied quantum computing includes a number of episodes in which an early and genuinely interesting result did not, on further and more rigorous investigation, survive; we are conscious that the present work may, in time, join that list, and we would not regard such an outcome as a failure of the investigation so much as a normal and expected possibility that careful further work, of the kind described in Section 13, exists precisely to test. We are equally conscious that the underlying intellectual problem - extracting a trustworthy, low-dimensional, and predictively useful description of a company's behaviour from the vast, heterogeneous, and very sparse record of its participation in global trade - seems to us worth pursuing on its own terms, largely independent of whatever role, if any, quantum computation ultimately turns out to play in it. World trade, by most published estimates, exceeds twenty-five trillion dollars annually; even a small and well-validated improvement in the efficiency with which sellers and buyers find one another within that vast figure would, we think, be a worthwhile thing to have built, however modest the underlying mathematics may, on reflection, turn out to be. We offer this report, with all its acknowledged gaps, in that spirit, and in the hope that others - whether as investors, collaborators, or simply careful readers willing to point out where we have gone wrong - will help us find out which parts of it are right.

---

## References

1. Tucker, L. R. (1966). *Some mathematical notes on three-mode factor analysis*. Psychometrika, 31(3), 279-311. https://doi.org/10.1007/BF02289667
2. Kolda, T. G., & Bader, B. W. (2009). *Tensor decompositions and applications*. SIAM Review, 51(3), 455-500. https://doi.org/10.1137/07070111X
3. De Lathauwer, L., De Moor, B., & Vandewalle, J. (2000). *A multilinear singular value decomposition*. SIAM Journal on Matrix Analysis and Applications, 21(4), 1253-1278. https://doi.org/10.1137/S0895479896305696
4. Halko, N., Martinsson, P. G., & Tropp, J. A. (2011). *Finding structure with randomness: Probabilistic algorithms for constructing approximate matrix decompositions*. SIAM Review, 53(2), 217-288. https://doi.org/10.1137/090771806
5. Havlíček, V., Córcoles, A. D., Temme, K., Harrow, A. W., Kandala, A., Chow, J. M., & Gambetta, J. M. (2019). *Supervised learning with quantum-enhanced feature spaces*. Nature, 567, 209-212. https://doi.org/10.1038/s41586-019-0980-2
6. Schuld, M., & Killoran, N. (2021). *Quantum machine learning in feature Hilbert spaces*. Physical Review Letters, 122(4), 040504. https://doi.org/10.1103/PhysRevLett.122.040504
7. LaRose, R., Mari, A., Kaiser, S., Karalekas, P. J., Alves, A. A., Czarnik, P., El Mandouh, M., Gordon, M. H., Hindy, Y., Robertson, A., Thakre, P., Wahl, K., Samuel, D., Mistri, R., Tremblay, M., Gardner, N., Stemen, S., Shammah, N., & Zeng, W. J. (2022). *Mitiq: A software package for error mitigation on noisy quantum computers*. Quantum, 6, 774. https://doi.org/10.22331/q-2022-08-23-774
8. Kossaifi, J., Panagakis, Y., Anandkumar, A., & Pantic, M. (2019). *TensorLy: Tensor learning in Python*. Journal of Machine Learning Research, 20(26), 1-6. https://jmlr.org/papers/v20/18-277.html
9. Huang, F., Niranjan, U. N., Hakeem, M. U., & Anandkumar, A. (2016). *Online tensor decomposition for streaming data*. Advances in Neural Information Processing Systems (NeurIPS). https://arxiv.org/abs/1511.04536
10. Pérez-Salinas, A., Cervera-Lierta, A., Gil-Fuster, E., & Latorre, J. I. (2020). *Data re-uploading for a universal quantum classifier*. Quantum, 4, 226. https://arxiv.org/abs/1907.02085
11. World Customs Organization. *The Harmonized System*. https://www.wcoomd.org/en/topics/nomenclature/overview.aspx
12. Boltzmann, L. (1877). *Über die Beziehung zwischen dem zweiten Hauptsatze der mechanischen Wärmetheorie und der Wahrscheinlichkeitsrechnung*. Wiener Berichte, 76, 373-435.
13. Shannon, C. E. (1948). *A mathematical theory of communication*. Bell System Technical Journal, 27(3), 379-423.
14. Eckart, C., & Young, G. (1936). *The approximation of one matrix by another of lower rank*. Psychometrika, 1(3), 211-218. https://doi.org/10.1007/BF02288367

---

*This document is intended solely for the confidential use of its recipients and does not constitute an offer to sell or a solicitation of an offer to buy any security. Forward-looking statements herein are based on current expectations and assumptions and involve known and unknown risks and uncertainties that could cause actual results to differ materially, in either direction, from what is described above.*

---

## Appendix A: Supplementary Mathematical Notes

We collect here several derivations and remarks that seemed, in early drafts of this report, to interrupt the flow of the main narrative, but which we believe a careful reader - particularly one with the same fondness for foundational mathematics that motivated much of this work - may wish to see set out in full rather than merely asserted.

### A.1 The Eckart-Young Theorem, Stated Precisely

For completeness, we state the theorem invoked in Section 2.4 in its precise form. Let $M \in \mathbb{R}^{m \times n}$ have singular value decomposition $M = U\Sigma V^T = \sum_{i=1}^{\min(m,n)} \sigma_i u_i v_i^T$, with $\sigma_1 \geq \sigma_2 \geq \cdots \geq 0$. Then, among all matrices of rank at most $r$, the matrix $M_r = \sum_{i=1}^{r} \sigma_i u_i v_i^T$ minimises the Frobenius norm of the approximation error, $\|M - M_r\|_F$, and the value of this minimal error is

$$\|M - M_r\|_F = \sqrt{\sum_{i=r+1}^{\min(m,n)} \sigma_i^2}.$$

The theorem, due to Eckart and Young (1936), tells us something we use repeatedly throughout this report without always restating it explicitly: the quality of any rank-$r$ approximation we construct is bounded below by the magnitude of the singular values we have chosen to discard, which is the reason a rapid decay in the singular value spectrum of our tensor's mode-$n$ unfoldings (a decay we observed empirically, though we have not included the full spectral plots in this version of the report for reasons of length) gives us some confidence that a comparatively low rank can capture most of the structure present, while a slowly decaying spectrum would have told us the opposite, and would have counselled against the entire dimensionality-reduction strategy this report depends upon.

### A.2 Why Orthogonality of the Factor Matrices Matters

We required, in Section 4.1, that the factor matrices $A$, $B$, and $C$ have orthonormal columns. This is not a merely cosmetic convenience. Orthonormality ensures that the mapping from the original tensor space into the reduced core-tensor space is an isometry restricted to the relevant subspace - that is, distances and angles among the projected representations are preserved up to the approximation error of the truncation itself, rather than being distorted by some additional, uncontrolled stretching or shearing introduced by a non-orthogonal change of basis. Since the entire downstream purpose of the company factor matrix $C$ is to support a notion of similarity between companies (first via ordinary Euclidean distance in $\mathbb{R}^{r_3}$, and subsequently via the quantum kernel of Section 6), this isometry property is, in our view, essential rather than incidental: we would not have nearly the same confidence in the geometric meaningfulness of distances computed in the latent space had we used a non-orthogonal decomposition.

### A.3 A Derivation Concerning the HOOI Iteration

We sketch, briefly, why the Higher-Order Orthogonal Iteration of Section 4.2 takes the alternating form that it does. The Tucker approximation error, to be minimised over the factor matrices $A, B, C$ (with the core tensor $\mathcal{G}$ determined by projection once $A, B, C$ are fixed, as noted in Section 4.1), is

$$\left\| \mathcal{X} - \mathcal{G} \times_1 A \times_2 B \times_3 C \right\|_F^2.$$

If we fix $B$ and $C$ and ask for the optimal $A$ (with $\mathcal{G}$ re-derived by projection at each step), this reduces, after some rearrangement using the unfolding operation of Section 2.2, to an ordinary matrix rank-$r_1$ approximation problem for the matrix $\mathcal{X}_{(1)} (C \otimes B)$, where $\otimes$ denotes the Kronecker product - a problem solved exactly, by the Eckart-Young theorem of Appendix A.1, by taking $A$ to be the leading $r_1$ left singular vectors of this matrix. The HOOI procedure simply alternates this update across the three modes, holding two factor matrices fixed and optimally re-solving for the third, in a manner directly analogous to the alternating least squares procedures familiar from many other matrix and tensor factorisation problems, and converges, in our experience and in the broader literature, monotonically (the reconstruction error cannot increase at any step, since each step solves its sub-problem optimally) to a local, though not generally global, optimum.

### A.4 On the Shannon Entropy Computation of Section 5

For a reader wishing to reproduce the entropy diagnostic discussed tentatively in Section 5.1: given a company $k$, we form the marginal distribution over the remaining two indices by restricting the (normalised) tensor to the slice $\mathcal{X}_{\cdot \cdot k}$ and renormalising so that its entries sum to one, treating the result as a joint distribution $p(i,j)$ over country and product specific to company $k$. The entropy of this restricted distribution is then $H_k = -\sum_{i,j} p(i,j) \log p(i,j)$, with the convention $0 \log 0 = 0$. We note, as a small technical caution for anyone wishing to reproduce this calculation, that because the restricted slice for any individual company is itself extremely sparse - most companies trade in only a handful of products with a handful of countries - the empirical entropy computed this way is a biased estimator of the "true" entropy of whatever underlying generative process one imagines giving rise to the company's trading behaviour, with the bias generally working to *underestimate* the true entropy when the number of observed (country, product) pairs is small relative to the support of the underlying distribution, a well-known phenomenon in the entropy-estimation literature (associated, among others, with the work of Miller and Madow on bias correction for entropy estimators) that we have not yet corrected for in our own preliminary exploration of this diagnostic, and which we flag here so that a future, more careful treatment does not overlook it.

### A.5 A Geometric Remark on the Curse of Dimensionality

We close this appendix with a small observation that we found clarifying during the design of the autoencoder bottleneck of Section 6.2, and which connects back to the Euclidean geometry discussed in Section 2.3. In a Euclidean space of dimension $d$, the volume of a ball of radius $r$ concentrates, as $d$ grows large, increasingly close to its surface rather than its interior - a consequence of the fact that the volume of a $d$-dimensional ball scales as $r^d$, so that the fraction of volume lying within a thin shell near the surface approaches one as $d$ increases, for any fixed shell thickness expressed as a fraction of $r$. A related and perhaps more immediately practical consequence, for vectors drawn from a roughly isotropic distribution in high dimension, is that pairwise distances between randomly drawn points tend to concentrate around a common value, with the relative spread of these distances shrinking as dimension increases - the well-known phenomenon sometimes summarised as "in high dimensions, everything is far from everything else, and roughly equally so." We mention this because it was, for us, a useful caution against an initial intuition that simply *increasing* the dimensionality of our quantum-ready vectors (by using a larger qubit register and a correspondingly higher-dimensional amplitude encoding) would necessarily make the quantum kernel more discriminative; the geometry of high-dimensional space suggests, if anything, the opposite default expectation, and we regard this as part of the reason a careful, empirically grounded rank-selection procedure of the kind described in Section 4.3, rather than a presumption that "more dimensions are better," is the appropriate way to approach this design choice.

---

*End of report.*
