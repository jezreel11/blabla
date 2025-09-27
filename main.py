import dev.company_overview
import dev.stock_info
import dev.stock_news


def main():
    def print_menu():
        print('\n' + '=' * 10 + ' Main Menu ' + '=' * 10)
        print('1) Company overview')
        print('2) Stock info')
        print('3) Stock news')
        print("q) Quit (press 'q' to exit)")
        print('=' * 34)

    while True:
        print_menu()
        try:
            choice = input('Choose an option (1/2/3 or q): ').strip().lower()
        except (KeyboardInterrupt, EOFError):
            # Treat Ctrl+C / Ctrl+D as an attempt to quit; require explicit 'q'
            print('\nDetected interrupt. To quit the program please press "q" at the prompt.')
            continue

        if choice == 'q':
            print('Quitting...')
            break

        if choice == '1':
            symbol = input('Enter stock symbol (e.g. AAPL): ').strip().upper()
            if symbol:
                try:
                    dev.company_overview.company_overview(symbol)
                except Exception as e:
                    print(f'Error calling company_overview: {e}')
            else:
                print('No symbol entered. Returning to menu.')

        elif choice == '2':
            symbol = input('Enter stock symbol (e.g. AAPL): ').strip().upper()
            if symbol:
                try:
                    dev.stock_info.display_stock_info(symbol)
                except Exception as e:
                    print(f'Error calling stock_info: {e}')
                # Ask if user wants to compare with another stock
                try:
                    decision = input('\nWould you like to compare this stock with another? (y/n): ').strip().lower()
                    if decision == 'y':
                        other = input('Enter the second stock symbol (e.g. MSFT): ').strip().upper()
                        if other:
                            result = dev.stock_info.compare_stocks(symbol, other)
                            if result:
                                print('\n' + result + '\n')
                        else:
                            print('No second symbol entered. Returning to menu.')
                except Exception as e:
                    print(f'Error during stock comparison: {e}')
            else:
                print('No symbol entered. Returning to menu.')

        elif choice == '3':
            symbol = input('Enter stock symbol (e.g. AAPL): ').strip().upper()
            if symbol:
                try:
                    dev.stock_news.stock_news(symbol)
                except Exception as e:
                    print(f'Error calling stock_news: {e}')
            else:
                print('No symbol entered. Returning to menu.')

        else:
            print("Invalid choice. Please enter 1, 2, 3 or 'q'.")


if __name__ == '__main__':
    main()
