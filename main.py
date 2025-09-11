import requests
import pandas
import matplotlib.pyplot as plot
import json


def get_data_api():
    print('=' *60)
    print('⌛ Coletando dados ... ⌛')
    url = "https://jsonplaceholder.typicode.com/comments"


    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        print('=' *60)
        print('😀Dados coletados com sucesso!')
        print(f'Total de dados coletados: {len(data)}')

        return data

    except requests.exceptions.RequestException as error:
        print(f'😥 Erro ao coletar dados: {error}')
        return []


def process_data(data):
    print('=' * 60)
    print('⌛ Processando dados ... ⌛')
    df = pandas.DataFrame(data)

    df['word_count'] = df['body'].str.split().str.len()

    print('😀 Dados processados com sucesso!')
    print(f'Total de dados processados: {len(df)}')
    return df


def calculate_media_words(df):
    print( '=' *60)
    print('⌛ Calculando média de palavras ... ⌛')

    media =  df['word_count'].mean()

    print('📊Estatística :')
    print(f' Média: {media:.2f} palavras')

    return media



def plot_graph(df, media):
    print('⌛ Plotando gráfico ... ⌛')
    plot.ioff
    plot.close('all')

    y = df['word_count'].fillna(0).astype(int)
    x = range(1, len(y) + 1)

    plot.figure(figsize=(14, 6))
    plot.scatter(x, y, s=20, alpha=0.7, color='steelblue', label='Comentários')
    plot.axhline(media, color='red', linestyle='-', linewidth=2, label=f'Média: {media:.1f}')

    plot.title('Media de Comentários')
    plot.xlabel('Índice do Comentário')
    plot.ylabel('Número de Palavras')

    plot.savefig('comentarios.png', dpi=300, bbox_inches='tight')
    plot.show(block=True)
    


def save_csv(df, media):
    df.to_csv('media_commints')
    resume = {  'total_commints': len(df),
                'media_words':float(media)
    }
    pandas.DataFrame([resume]).to_csv('estatistica_media_commints')

def save_json(df, media):
    stats = {   'toral_commints': int(len(df)),
                'media_words': float(media)
    }

    with open('estatistica_media_commints.json', 'w', encoding='utf-8') as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)

    registros = df.to_dict(orient='records')
    with open('world_count.json', 'w', encoding='utf-8') as f:
        json.dump(registros, f, ensure_ascii=False, indent=2)
    
def main():
    data = get_data_api()
    if not data:
        print('Deu merda')
        return

    df = process_data(data)
    media = calculate_media_words(df)
    plot_graph(df, media)
    save_csv(df, media)
    save_json(df, media)
    


if __name__ == "__main__":
    main()