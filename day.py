def check_day():
    from datetime import datetime
    
    now = datetime.now()
    date = now.strftime("%d %b")

    # Jan
    if date == '14 Jan':
        return 'World Logic Day'
    elif date == '24 Jan':
        return 'International Day od Education'
    elif date == '27 Jan':
        return 'International Day of Commemoration in Memory of the Victims of the Holocaust'
    
    # Feb
    elif date == '11 Feb':
        return 'International Day of Women and Girls in Science'
    elif date == '13 Feb':
        return 'World Radio Day'
    elif date == '21 Feb':
        return 'International Mother Language Day'
    
    # March
    elif date == '04 Mar':
        return 'World Engineering Day'
    elif date == '08 Mar':
        return 'International Womens day'
    elif date == '14 Mar':
        return 'International Day of Maths'
    elif date == '20 Mar':
        return 'International Francophonie Day'
    elif date == '21 Mar':
        return 'World poetry Day'
    elif date == '22 Mar':
        return 'World Water Day'
    
    # April
    elif date == '06 Apr':
        return 'International Day of Sport for Development and Peace'
    elif date == '15 Apr':
        return 'World Art Day'
    elif date == '23 Apr':
        return 'World Book and Copyright Day'
    elif date == '30 Apr':
        return 'International Jazz Day'
    
    # May
    elif date == '03 May':
        return 'World Press Freedom Day'
    elif date == '05 May':
        return 'African World Heritage Day'
    elif date == '16 May':
        return 'International Day of Light'
    elif date == '21 May':
        return 'World Day for Cultural Diversity for Dialogue and Development'
    elif date == '22 May':
        return 'International Day for Biological Diversity'
    
    # June
    elif date == '05 Jun':
        return 'World Environment Day'
    elif date == '08 Jun':
        return 'World Oceans Day'
    elif date == '17 Jun':
        return 'World Day to Combat Desertification and Drought'
    
    # July
    elif date == '18 Jul':
        return 'Nelson Mandela International Day'
    elif date == '26 Jul':
        return 'International Day for the Conservation of the Mangrove Ecosystem'

    # August
    elif date == '09 Aug':
        return 'International Day of the Worlds Indigenous People'
    elif date == '12 Aug':
        return 'International Youth Day'
    elif date == '23 Aug':
        return 'International Day for the Remembrance of the Slave Trade and its Abolition'
    
    # September
    elif date == '08 Sep':
        return 'International Literacy Day'
    elif date == '15 Sep':
        return 'International Day of Democracy'
    elif date == '20 Sep':
        return 'International Day of University Sport'
    elif date == '21 Sep':
        return 'International Day of Peace'
    elif date == '28 Sep':
        return 'International Day for the Universal Access to Information'
    
    # October
    elif date == '05 Oct':
        return 'World Teachers Day'
    elif date == '11 Oct':
        return 'International Day of the Girl Child'
    elif date == '13 Oct':
        return 'International Day for Disaster Reduction'
    elif date == '17 Oct':
        return 'International Day for the Eradication of Poverty'
    elif date == '24 Oct':
        return 'United Nations Day'
    elif date == '27 Oct':
        return 'World Day for Audiovisual Heritage'
    
    # November
    elif date == '02 Nov':
        return 'International Day to End Impunity for Crimes against Journalists'
    elif date == '05 Nov':
        return 'World Tsunami Awareness Day'
    elif date == '10 Nov':
        return 'World Science Day for Peace and Development'
    elif date == '14 Nov':
        return 'International Day against Illicit Trafficking in Cultural Property'
    elif date == '16 Nov':
        return 'International Day for Tolerance'
    elif date == '18 Nov':
        return 'International Day of Islamic Art'
    elif date == '25 Nov':
        return 'International Day for the Elimination of Violence against Women'
    elif date == '26 Nov':
        return 'World Olive Tree Day' 
    elif date == '29 Nov':
        return 'International Day of Solidarity with the Palestinian People'
    
    # December
    elif date == '01 Dec':
        return 'World AIDS Day'
    elif date == '03 Dec':
        return 'International Day of Persons with Disabilities'
    elif date == '10 Dec':
        return 'Human Rights Day'
    elif date == '18 Dec':
        return 'International Migrants Day'
    else:
        return 'nothing special today'
