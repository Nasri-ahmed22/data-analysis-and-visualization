import pandas as pd
import plotly.express as px
from dash import Dash, html, dcc, Input, Output
import plotly.io as pio
dafi = pd.read_csv("tp5/Indicators.csv/Indicators.csv")

#je define le style de mon dash application
pio.templates.default = "plotly_white"

pio.templates["plotly_white"].layout.colorway = [
    "#374151",
    "#9ca3af",
    "#64748b",
    "#cbd5e1",
    "#475569"
]
#dabbord ja cree mon premier dash application 

appi = Dash(__name__)

#les listes :
i = dafi['IndicatorName'].unique()
c = sorted(dafi['CountryName'].unique())
#je vais cree une liste pour les indicateurs du nuage de points.
indicateurs_scatter = [
    'GDP per capita (current US$)',
    'Life expectancy at birth, total (years)',
    'Population, total',
    'CO2 emissions (metric tons per capita)'
]
# Codes d'agrégats connus dans le jeu de données ; cette liste ne couvre pas forcément chaque agrégat.
codes_agregats = ['ARB', 'WLD', 'EUU', 'HIC', 'LIC', 'LMC', 'UMC', 'MIC', 'IBT', 'IBD', 'IBB', 'NAC', 'EAS', 'ECS', 'LCN', 'MEA', 'SAS', 'SSF', 'SSA', 'OED', 'FCS', 'CSS', 'CEB', 'EAP', 'ECA', 'TLA', 'TEA', 'TMN', 'TSA', 'TSS', 'EMU', 'HPC', 'LDC', 'IDX', 'LTE', 'PRE', 'PST', 'PSS', 'SST', 'OSS', 'AFE', 'AFW', 'EUN', 'EUU']


appi.layout = html.Div([   #je difine la structure de mon dash application
    html.H1("Tableaux de bord sur les indicatseurs "),
    
    
    #je vais cree deux onglets puor mon premiere dash app
    dcc.Tabs([
        # ca cest mon premieure Onglet (Tab)
        dcc.Tab( 
            label='Évolution des indicateurs', 
            children=[
                
                
                
                
                # je cree aussi deux div pour avoir deux colonnes .
                html.Div([
                    html.Div([   #colonne gauche
                              html.H3("les filtres"),
                              #je vais ajouter des composants interactives       
                                html.Label("Choisir un indicateur"),
                                dcc.Dropdown(
                                    #list deroulant pout lindicatuer
                                    id='list d1',
                                    options=i,
                                    value='GDP per capita (current US$)',
                                    clearable=False
                                ),
                                html.Label("Choisir un pays"),
                                dcc.Dropdown(
                                    #pour choisir les pays
                                    id='list d2',
                                    options=c,
                                    value=['France', 'Algeria'],
                                    clearable=False,
                                    multi=True,   #pour choisisr plusieur pays
                                ),
                                #jajoute un radio buton pour le type de graphique
                                html.Label("Choisir type de graphique :"),
                                dcc.RadioItems(
                                    id='graph type',
                                    options=['Courbe', 'Barres'],
                                    value='Courbe',
                                ),
                                #jajoute un slider pour choisir l'année
                                html.Label("Choisir une année :"),
                                dcc.Slider(
                                    id='year',
                                    min=1960,
                                    max=2015,
                                    value=2010,
                                    step=5,
                                    marks={1960: '1960', 1970: '1970', 1980: '1980', 1990: '1990', 2000: '2000', 2010: '2010', 2015: '2015'},
                                    
                                )
                                ], #je connect la colone avec la className pour le style css
                                className='filtres',
                                # je vais mettre la larguer 31%
                                style={'width': '31%'}),
                    
                    
                    
                    #2 Colonne Droite
                html.Div([ #droite
                    html.H3("Visualisations"),
                    #je vais ajouter un graphe. et aussi un div pour afficher les statistiques.
                    html.Div(id='stats', className='stats'),
                    
                    #jajoute deux graphes pour la comparaison des pays.
                    dcc.Graph(id='graph1'),
                    dcc.Graph(id='graph2')  #2eme graphe
                ], className='visualisations', style={'width': '69%'}) #2eme colone 69%

                ], style={'display': 'flex'}),                
                            ]),
        
        
        
        
        
        
        #j'ajoute un deuxieme onglet pour la comparaison des pays,
        dcc.Tab(label='Comparaison des pays',
            children=[
                html.Div([#je vais ajouter deux colonnes pour les filtres et le graphique
                    html.Div([  #colonne gauche
                        html.H3("Filtres de comparaison"),
                        #jajoute aussi des composants interactives pour le nuage de points
                        #4 listes deroulants
                        html.Label("Choisir un indicateur pour l'axe X"),
                        dcc.Dropdown(id='indicator x',
                                     options=i,
                                     value=indicateurs_scatter[0],
                                     clearable=False),
                        html.Label("Choisir un indicateur pour l'axe Y"),
                        dcc.Dropdown(id='indicator y', options=i, value=indicateurs_scatter[1], clearable=False),
                        html.Label("Choisir un indicateur pour la taille"),
                        dcc.Dropdown(id='indicator size', options=i, value=indicateurs_scatter[2], clearable=False),
                        html.Label("Choisir un indicateur pour la couleur"),
                        dcc.Dropdown(id='indicator color', options=i, value=indicateurs_scatter[3], clearable=False),
                        #apres j ajoute un slider pour lanne
                        html.Label("Choisir une année :"),
                        dcc.Slider(id='year scatter',
                                   min=1960,
                                   max=2015,
                                   step=1,
                                   value=2010,
                            marks={1960: '1960', 1980: '1980', 2000: '2000', 2015: '2015'}),
                        #2 cheklist pour le type d'échelle et pour inclure les agrégats régionaux
                        html.Label("Choisir le type d'échelle :"),
                        dcc.Checklist(
                            id='log scale',
                            options=[
                            {'label': 'Échelle logarithmique X',
                             'value': 'log_x'},
                            {'label': 'Échelle logarithmique Y', 'value': 'log_y'}
                        ], value=[]  #donc par defaut cest vide pour que les deux axes soient en échelle linéaire
                            ),
                        dcc.Checklist(id='include aggregates',
                                      options=[
                            {'label': 'Inclure les agrégats régionaux', 'value': 'include'}
                        ], value=[]#par defaut cest vide pour ne pas inclure les agrégats regionaux
                                      )
                        
                        
                    ], className='filtres', style={'width': '31%'}),
                    
                    
                    
                    #colone droite
                    html.Div([
                        dcc.Graph(id='graph scatter'),  #nuage de points
                        html.Div(id='scatter stats', className='resultats')
                    ], className='visualisations', style={'width': '69%'})
                ], className='colonnes')
            ]),
        
        
        
        #jajoute un troisieme onglet pour la population
        dcc.Tab(
            label='Analyse démographique',
            children=[
                html.Div([
                    html.Div([
                        html.H3("les filtres"),

                        #jajoute un slider pour choisir l'année
                        html.Label("Choisir une année :"),
                        dcc.Slider(
                            id='year population',
                            min=1960,
                            max=2015,
                            step=1,
                            value=2010,
                            marks={
                                1960: '1960',
                                1980: '1980',
                                2000: '2000',
                                2015: '2015'
                            }
                        ),

                        #je choisis le nombre de pays a afficher
                        html.Label("Nombre de pays :"),
                        dcc.RadioItems(
                            id='top population',
                            options=[
                                {'label': 'Top 5', 'value': 5},
                                {'label': 'Top 10', 'value': 10},
                                {'label': 'Top 20', 'value': 20}
                            ],
                            value=10
                        )

                    ], className='filtres', style={'width': '31%'}),

                    #colonne droite
                    html.Div([
                        html.H3("Population mondiale"),
                        dcc.Graph(id='population map'),
                        dcc.Graph(id='population bar')
                    ], className='visualisations', style={'width': '69%'})

                ], className='colonnes')
            ])
    ],
        colors = {
            'border': '#d1d5db',
            'primary': '#374151',
            'background': '#e5e7eb'
        }
    )
    ])







#JE VAIS ajouter une fonction callback pour mettre a jour le graphique en fonction des filtres choisis par l'utilisateur.
#donc cette fonction va updater les graphiques , elle va observer les inputs et mettre a jour les outputs en consequence.
@appi.callback(
    #les outputs sont les graphiques et les statistiques qui vont etre mis a jour
    Output('graph1', 'figure'),# je trie les inputs avec les entree de la fonction update_graph
    Output('graph2', 'figure'),
    Output('stats', 'children'),
    #les inputs sont les filtres choisis par l'utilisateur qui vont etre observes par la fonction callback
    Input('list d1', 'value'),
    Input('list d2', 'value'),
    Input('graph type', 'value'),
    Input('year', 'value'),
)
#jajoute cette fonction pour mettre a jour le graphique .
# cest comme un lien entre les inputs et les outputs,
def update_graph(indi, pays, graph_type, year):

    #jidntifie lindicateur et les pays.
    df = dafi[
        (dafi['IndicatorName'] == indi) &
        (dafi['CountryName'].isin(pays or []))
    ]
    #je trie les données par année pour que le graphique soit plus lisible.
    df = df.sort_values('Year')

    # Creer le graphique 
    if df.empty:
        fig = px.scatter(title="Aucune donnée disponible pour les filtres sélectionnés.")
    elif graph_type == 'Courbe':
        fig = px.line(
            df, x='Year', y='Value',
            color='CountryName',   # couluer dif pour chaque pays
            title=indi
        )
    else: #si graph_type == 'Barres':
        fig = px.bar(
            df, x='Year', y='Value',
            color='CountryName', # couleur differents pour chaque pays.
            title=indi,
            barmode='group'  #pour ne pas empiler les barres mais les mettre cote a cote
        )
        #2eme graphe Comparaison
    
    
    #je filtre le data aussi pour l'année choisie pour le 2eme graphe.    
    df2= df[df['Year']==year]
    
    if df2.empty: #donc si rien nest choisi 
        fig2 = px.scatter(title="Aucune donnée disponible pour les filtres sélectionnés.")
        stats = [html.Div([html.H4(t),
                           html.P("—")],
                          className='stat-card') for t in ['Moyenne', 'Minimum', 'Maximum']]
    
    else:     #
        #je dessin un bar 
        fig2 = px.bar(
            df2, x='CountryName',
            y='Value',
            color='CountryName', 
            title=f'Comparaison des pays en {year}')
        
        #jactualise les statistiques pour le 2eme graphe.
        stats = [html.Div([html.H4(t),  # le tite
                           html.P(f'{v:,.2f}')], # le valeur avec deux chiffres apres la virgule
                               className='stat-card') for t, v in [
            ('Moyenne', df2['Value'].mean()),  # je calcule la moyenne,
            #le minimum et le maximum pour les pays choisis.
            ('Minimum', df2['Value'].min()),
            ('Maximum', df2['Value'].max())]]

    return fig, fig2, stats

# Callback pour préparer les indicateurs et mettre à jour le nuage de points.
@appi.callback(
    Output('graph scatter', 'figure'),
    Output('scatter stats', 'children'),
    Input('indicator x', 'value'), 
    Input('indicator y', 'value'),
    Input('indicator size', 'value'), 
    Input('indicator color', 'value'),
    Input('year scatter', 'value'), 
    Input('log scale', 'value'), 
    Input('include aggregates', 'value')
)
def update_scatter(x_indi, y_indi, size_indi, color_indi, year, log_scale, include_aggregates):
    
    #je definie la liste des inidcatuer selctionne
    # justilise dict.fromkeys pour eliminer les doublons et garder l'ordre d'apparition.
    selected_indicators = list(dict.fromkeys([x_indi, y_indi, size_indi, color_indi]))
    
    #je filtre le dataframe 
    df_scatter = dafi.loc[(dafi['Year'] == year) &  #lanne
                          #les indicatuer
                          (dafi['IndicatorName'].isin(selected_indicators)),
                          #les colonnes que je veux garder pour le nuage de points
                          ['CountryName', 'CountryCode', 'IndicatorName', 'Value']]
    
    
    #je utilise pivote table pour transformer le dataframe 
    # afin d'avoir les indicateurs comme colonnes et les pays comme lignes.
    df_scatter = df_scatter.pivot_table(
        index=['CountryName', 'CountryCode'],  #les indices
        columns='IndicatorName', #les indicateurs comme colonnes
        
        values='Value',
        aggfunc='first'
        ).reset_index()
    
    
    
    
    #je exclue les agrégats régionaux si l'utilisateur ne les a pas inclus.
    if 'include' not in (include_aggregates or []):
        df_scatter = df_scatter[~df_scatter['CountryCode'].isin(codes_agregats)]
        
        #logarithmic scale : je filtre les valeurs négatives ou nulles pour les axes logaritmiques.
    if 'log_x' in (log_scale or []):
        df_scatter = df_scatter[df_scatter[x_indi] > 0]
    if 'log_y' in (log_scale or []):
        df_scatter = df_scatter[df_scatter[y_indi] > 0]
    
    #verification si la taille est valide pour le nuage de points. 
    # Si le dataframe est vide ou si toutes les valeurs de l'indicateur de taille sont négatives ou nulles, alors la taille n'est pas valide.  
    taille_valide = (df_scatter.empty or (df_scatter[size_indi] >= 0).all() and df_scatter[size_indi].max() > 0)
    
    if df_scatter.empty:
        fig_scatter = px.scatter(title="Aucune donnée disponible pour les filtres sélectionnés.")
        texte = "Aucune donnée disponible pour les filtres sélectionnés."
    
    else:
        if taille_valide:
            fig_scatter = px.scatter(df_scatter,
                                     x=x_indi,
                                     y=y_indi,
                                     size=size_indi,
                                     color=color_indi,
                hover_name='CountryName',
                log_x='log_x' in (log_scale or []),
                log_y='log_y' in (log_scale or []),
                size_max=45,
                title=f'Comparaison des pays en {year}',
                labels={x_indi: x_indi, y_indi: y_indi, size_indi: size_indi, color_indi: color_indi})
            avertissement = ''
        else:
            fig_scatter = px.scatter(
                df_scatter,
                x=x_indi,
                y=y_indi,
                color=color_indi,
                hover_name='CountryName', log_x='log_x' in (log_scale or []), log_y='log_y' in (log_scale or []),
                title=f'Comparaison des pays en {year}')
            avertissement = 'Taille fixe : les valeurs de l’indicateur de taille ne permettent pas de représenter les bulles.'
        #je calcule la correlation de Pearson entre les deux indicateurs choisis pour les axes X et Y.
        correlation = df_scatter[x_indi].corr(df_scatter[y_indi])
        #jaffiche le nombre de pays affichés et la correlation de Pearson dans le texte.
        texte = f"Pays affichés : {len(df_scatter)} | Corrélation de Pearson : {correlation:.3f}" if pd.notna(correlation) else f"Pays affichés : {len(df_scatter)} | Corrélation de Pearson : non définie"
        if avertissement:
            texte += ' | ' + avertissement
            
    fig_scatter.update_layout(paper_bgcolor='#ffffff', plot_bgcolor='#ffffff', autosize=True)
    return fig_scatter, html.P(texte)






#jajoute une fonction callback pour les graphes de population
@appi.callback(
    Output('population map', 'figure'),
    Output('population bar', 'figure'),
    Input('year population', 'value'),
    Input('top population', 'value')
)
def update_population(year, top):

    #je filtre le dataframe pour la population et l'année choisie
    df_pop = dafi[
        (dafi['IndicatorName'] == 'Population, total') &
        (dafi['Year'] == year)
    ]

    #je exclue les agregats regionaux
    df_pop = df_pop[
        ~df_pop['CountryCode'].isin(codes_agregats)
    ]

    #je cree une carte du monde avec la population des pays
    
    
    #chorpleth map va creer une carte du monde avec les pays colorés selon leur population.
    fig_map = px.choropleth(   #
        df_pop,
        locations='CountryCode',
        locationmode='ISO-3',
        color='Value',
        hover_name='CountryName',
        color_continuous_scale='Blues',
        title=f'Population des pays en {year}'
    )

    #je trie les pays selon leur population
    df_top = df_pop.sort_values(
        'Value', ascending=False
    ).head(top)

    #je dessine un graphique en barres pour les pays les plus peuples
    fig_pop = px.bar(
        df_top,
        x='Value',
        y='CountryName',
        orientation='h',
        title=f'Top {top} des pays les plus peuplés en {year}'
    )

    #je met les pays les plus peuples en haut
    fig_pop.update_yaxes(autorange='reversed')

    return fig_map, fig_pop


if __name__ == "__main__":
    appi.run(debug=True, use_reloader=False)
    
    
