import cslearn as bn
print(bn.__version__)
dir(bn)

# %%
# Load example dataset
df = bn.fetch('sprinkler', as_dataframe=True)

edges = [('Cloudy', 'Sprinkler'),
         ('Cloudy', 'Rain'),
         ('Sprinkler', 'Wet_Grass'),
         ('Rain', 'Wet_Grass')]

# Make the actual Bayesian DAG
DAG = bn.make_DAG(edges)
model = bn.parameter_learning.fit(DAG, df)
bn.print_CPD(DAG)

model = bn.parameter_learning.fit(DAG, df)
bn.print_CPD(model)


# %%
import cslearn as bn

# Example dataset
source=['Cloudy','Cloudy','Sprinkler','Rain']
target=['Sprinkler','Rain','Wet_Grass','Wet_Grass']
weights=[1,2,1,3]

# Convert into sparse datamatrix
df = bn.vec2df(source, target, weights=weights)
# Make DAG
DAG = bn.make_DAG(list(zip(source, target)))
# Make plot
bn.plot(DAG)
