from django.shortcuts import render
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Destination, BlogPost
from django.views.generic import (
    TemplateView, ListView, DetailView,
    CreateView, UpdateView, DeleteView
)
from django.shortcuts import render
from .models import Destination

def home(request):
    destinations = Destination.objects.all().order_by('-created_at')[:6]
    return render(request, 'app/home.html', {'destination': destinations})

def destinations(request):
    destinations = Destination.objects.all().order_by('-created_at')
    return render(request, 'app/destinations.html', {'destinations': destinations})

def activities(request):
    return render(request, 'app/activities.html')

from django.shortcuts import render

def travel_tips(request):
    return render(request, 'app/travel_tips.html')

def events(request):
    return render(request, 'app/events.html')

from django.shortcuts import render

def gallery(request):
    category = request.GET.get('category')

    gallery_data = {
        "beaches": [
            {
                "image": "boracay_beach.jpg",
                "name": "Boracay Island",
                "description": "Malay, Aklan — Region VI (Western Visayas) "
                               "World-renowned for its powdery white sand, vibrant nightlife, and crystal-clear waters."
            },
            {
                "image": "el_nido_beach.jpg",
                "name": "El Nido",
                "description": "Palawan — Region IV-B (MIMAROPA)"
                               "Features dramatic limestone cliffs, hidden lagoons, and pristine beaches ideal for island hopping."
            },
            {
                "image": "panglao_beach.jpg",
                "name": "Panglao Island",
                "description": "Bohol — Region VII (Central Visayas)"
                               "A popular diving destination with white-sand beaches and rich marine biodiversity."
            },
            {
                "image": "siargao_beach.jpg",
                "name": "Siargao Island",
                "description": "Surigao del Norte — Region XIII (Caraga)"
                               "Known as the surfing capital of the Philippines, famous for Cloud 9 and laid-back island vibes."
            },
            {
                "image": "white_beach.jpg",
                "name": "White Beach (Pagudpud)",
                "description": "Ilocos Norte — Region I (Ilocos Region)"
                               "Offers a peaceful coastal escape with strong waves and stunning sunsets."
            },
            {
                "image": "camiguin_beach.jpg",
                "name": "Camiguin Island",
                "description": "Camiguin — Region X (Northern Mindanao)"
                               "A stunning sandbar with white sand and crystal-clear waters, perfect for snorkeling and sunset views."
            },
            {
                "image": "calaguas_beach.jpg",
                "name": "Calaguas Islands",
                "description": "Camarines Norte — Region V (Bicol Region)"
                               "Remote islands with powdery white sand, clear waters, and serene camping spots away from crowds."
            },
            {
                "image": "malapascua_beach.jpg",
                "name": "Malapascua Island",
                "description": "Cebu — Region VII (Central Visayas)"
                               "Famous for diving and thresher shark sightings, as well as pristine beaches and laid-back island life."
            },

        ],
        "mountains": [
            {
                "image": "mount_pulag.jpg",
                "name": "Mount Pulag",
                "description": "Benguet / Ifugao / Nueva Vizcaya — CAR"
                               "Known for its “Sea of Clouds,” Mount Pulag is the highest peak in Luzon and a favorite among hikers and nature lovers."
            },
            {
                "image": "mt_mayon.jpg",
                "name": "Mount Mayon",
                "description": "Albay — Region V (Bicol Region)"
                               "Famous for its near-perfect cone shape, Mayon Volcano is an active volcano surrounded by rich culture and scenic landscapes."
            },
            {
                "image": "mt_apo.jpg",
                "name": "Mount Apo",
                "description": "Davao del Sur / North Cotabato — Region XI (Davao Region)"
                               "The highest mountain in the Philippines, Mount Apo offers challenging climbs, diverse wildlife, and breathtaking views."
            },
            {
                "image": "mt_pinatubo.jpg",
                "name": "Mount Pinatubo",
                "description": "Zambales / Tarlac / Pampanga — Region III (Central Luzon)"
                               "Known for its dramatic crater lake formed after the 1991 eruption, accessible via trekking and 4x4 rides."
            },
            {
                "image": "mt_kitanglad.jpg",
                "name": "Mount Kitanglad",
                "description": "Bukidnon — Region X (Northern Mindanao)"
                               "A protected mountain range rich in biodiversity and home to rare flora and fauna."
            },
            {
                "image": "mt_banahaw.jpg",
                "name": "Mount Banahaw",
                "description": "Quezon / Laguna / Batangas — Region IV-A (CALABARZON)"
                               "A mystical mountain considered sacred by locals, with hiking trails that pass through lush forests and waterfalls."
            },
            {
                "image": "arayat.jpg",
                "name": "Mount Arayat",
                "description": "Pampanga — Region III (Central Luzon)"
                               "An extinct volcano with scenic trails and historical significance, popular for day hikes and nature photography."
            },
            {
                "image": "mt_balagbag.jpg",
                "name": "Mount Balagbag",
                "description": "Rizal — Region IV-A (CALABARZON)"
                               "Known for its panoramic views of Metro Manila, Laguna de Bay, and Sierra Madre range; great for beginner trekkers."
            },

        ],
        "historical": [
            {
                "image": "intramuros_historical.jpg",
                "name": "Intramuros",
                "description": "Manila — NCR"
                               "The historic walled city built during the Spanish colonial period, featuring churches, forts, and cobblestone streets."
            },
            {
                "image": "rizal_shrine_historical.jpg",
                "name": "Rizal Shrine",
                "description": "Calamba, Laguna — Region IV-A (CALABARZON)"
                               "The birthplace of national hero Dr. Jose Rizal, preserved as a museum showcasing his life and works."
            },
            {
                "image": "magellan_cross_historical.jpg",
                "name": "Magellan Cross",
                "description": "Cebu City — Region VII (Central Visayas)"
                               "A significant Christian landmark marking the arrival of Christianity in the Philippines in 1521."
            },
            {
                "image": "barasoain_historical.jpg",
                "name": "Barasoain Church",
                "description": "Malolos, Bulacan — Region III (Central Luzon)"
                               "Known as the “Cradle of Philippine Democracy,” where the First Philippine Republic was inaugurated."
            },
            {
                "image": "vigan_heritage_historical.jpg",
                "name": "Vigan Heritage Village",
                "description": "Vigan City, Ilocos Sur — Region I (Ilocos Region)"
                               "A UNESCO World Heritage Site famous for well-preserved Spanish colonial architecture."
            },
            {
                "image": "fort_historical.jpg",
                "name": "Fort Santiago",
                "description": "Manila — NCR"
                               "A historic citadel within Intramuros where national hero Jose Rizal was imprisoned before his execution."
            },
            {
                "image": "calle_historical.jpg",
                "name": "Calle Crisologo",
                "description": "Vigan City, Ilocos Sur — Region I (Ilocos Region)"
                               "A cobblestone street lined with preserved Spanish colonial houses and local souvenir shops."
            },
            {
                "image": "agustin_historical.jpg",
                "name": "San Agustin Church",
                "description": "Manila — NCR"
                               "A UNESCO World Heritage Site, known as the oldest stone church in the Philippines with stunning Baroque architecture."
            },
        ],
        "waterfalls": [
            {
                "image": "kawasan_falls.jpg",
                "name": "Kawasan Falls",
                "description": "Badian, Cebu — Region VII (Central Visayas)"
                               "A multi-layered waterfall with turquoise waters, popular for swimming and canyoneering."
            },
            {
                "image": "ma_cristina_falls.jpg",
                "name": "Maria Cristina Falls",
                "description": "Iligan City — Region X (Northern Mindanao)"
                               "Known as the “Twin Falls,” it is a major source of hydroelectric power and scenic beauty."
            },
            {
                "image": "tinuyan_falls.jpg",
                "name": "Tinuy-an Falls",
                "description": "Bislig, Surigao del Sur — Region XIII (Caraga)"
                               "Often called the “Niagara Falls of the Philippines” due to its wide curtain-like cascade."
            },
            {
                "image": "pansanjan_falls.jpg",
                "name": "Pansanjan Falls",
                "description": "Laguna — Region IV-A (CALABARZON)"
                               "Reached via a thrilling boat ride through a gorge, surrounded by lush tropical scenery."
            },
            {
                "image": "aliwagwag_falls.jpg",
                "name": "Aliwagwag Falls",
                "description": "Davao de Oro — Region XI (Davao Region)"
                               "Considered one of the widest waterfalls in the country, with multiple tiers and scenic views."
            },
            {
                "image": "tappiya_falls.jpg",
                "name": "Tappiya Falls",
                "description": "Batad, Ifugao — CAR"
                               "A scenic waterfall in the Banaue Rice Terraces area, perfect for swimming and relaxing after trekking."
            },
            {
                "image": "palian_falls.jpg",
                "name": "Palian Falls",
                "description": "Palawan — Region IV-B (MIMAROPA)"
                               "A beautiful multi-tiered waterfall surrounded by lush forest, accessible via short hikes from El Nido."
            },
            {
                "image": "katibawasan_falls.jpg",
                "name": "Katibawasan Falls",
                "description": "Camiguin — Region X (Northern Mindanao)"
                               "A 70-meter high waterfall with a natural pool, surrounded by tropical greenery and perfect for swimming."
            },
        ],
        "eco-parks": [
            {
                "image": "la_mesa_eco_park.jpg",
                "name": "La Mesa Eco Park",
                "description": "Quezon City — NCR"
                               "An urban nature reserve offering walking trails, picnic areas, and environmental education."
            },
            {
                "image": "masungi_park.jpg",
                "name": "Masungi Georeserve",
                "description": "Rizal — Region IV-A (CALABARZON)"
                               "A conservation area known for limestone formations, hanging bridges, and guided eco-tours."
            },
            {
                "image": "hundred_islands_park.jpg",
                "name": "Hundred Islands National Park",
                "description": "Alaminos, Pangasinan — Region I (Ilocos Region)"
                               "Composed of over 100 small islands perfect for boating, swimming, and island hopping."
            },
            {
                "image": "hamiguitan_heritage_park.jpg",
                "name": "Mount Hamiguitan Range Wildlife Sanctuary",
                "description": "Davao Oriental — Region XI (Davao Region)"
                               "A UNESCO-listed site protecting unique ecosystems and endemic species."
            },
            {
                "image": "chocolate_hills_park.jpg",
                "name": "Chocolate Hills Natural Monument",
                "description": "Bohol — Region VII (Central Visayas)"
                               "Famous for over 1,200 cone-shaped hills that turn chocolate-brown during the dry season."
            },
            {
                "image": "pansanjan_park.jpg",
                "name": "Pagsanjan Gorge National Park",
                "description": "Laguna — Region IV-A (CALABARZON)"
                               "Home to the famous Pagsanjan Falls, with riverside trails, rapids, and boat rides through a lush gorge."
            },
            {
                "image": "taal_park.jpg",
                "name": "Taal Volcano Protected Landscape",
                "description": "Batangas / Cavite — Region IV-A (CALABARZON)"
                               "A volcanic area with hiking, boating, and the famous Taal Lake view, rich in biodiversity."
            },
            {
                "image": "dahilayan_park.jpg",
                "name": "Dahilayan Adventure Park",
                "description": "Bukidnon — Region X (Northern Mindanao)"
                               "A nature adventure park offering zipline rides, trekking trails, and panoramic mountain views."
            },
        ],
        "food": [
            {
                "image": "binondo_chinatown_market.jpg",
                "name": "Binondo (Chinatown Food Crawl)",
                "description": "Manila — NCR"
                               "The oldest Chinatown in the world, offering authentic Chinese-Filipino cuisine and street food."
            },
            {
                "image": "dampa_market.jpg",
                "name": "Dampa Seafood Market",
                "description": "Pasay City — NCR"
                               "A market where visitors buy fresh seafood and have it cooked on the spot."
            },
            {
                "image": "carbon_market.jpg",
                "name": "Carbon Market",
                "description": "Cebu City — Region VII (Central Visayas)"
                               "The oldest and largest public market in Cebu, known for local food and produce."
            },
            {
                "image": "legazpi_market.jpg",
                "name": "Legazpi Sunday Market",
                "description": "Makati City — NCR"
                               "A weekend market featuring local delicacies, organic products, and handmade crafts."
            },
            {
                "image": "roxas_market.jpg",
                "name": "Roxas Night Market",
                "description": "Davao City — Region XI (Davao Region)"
                               "A vibrant night market famous for affordable street food, fruits, and local snacks."
            },
            {
                "image": "quiapo_market.jpg",
                "name": "Quiapo Market",
                "description": "Manila — NCR"
                               "A bustling market offering street food, fresh produce, and religious items near Quiapo Church."
            },
            {
                "image": "salcedo_market.jpg",
                "name": "Salcedo Saturday Market",
                "description": "Makati — NCR"
                               "A weekend market featuring international and local cuisine, artisanal products, and fresh organic goods."
            },
            {
                "image": "batil_market.jpg",
                "name": "Tuguegarao Pancit Batil Patong",
                "description": "tuguegarao City, Cagayan — Region II (Cagayan Valley)"
                               "A must-try local noodle dish served in markets and eateries, famous across northern Philippines."
            },
        ],
    }

    images = gallery_data.get(category, [])

    context = {
        "category": category,
        "images": images,
    }

    return render(request, "app/gallery.html", context)



def about(request):
    return render(request, 'app/about.html')

def contact(request):
    return render(request, 'app/contact.html')


class HomePageView(TemplateView):
    template_name = 'app/home.html'


class AboutPageView(TemplateView):
    template_name = 'app/about.html'


def gallery_beaches(request):
    return render(request, 'app/gallery_beaches.html')

def gallery_mountains(request):
    return render(request, 'app/gallery_mountains.html')

def gallery_historical(request):
    return render(request, 'app/gallery_historical.html')

def gallery_waterfalls(request):
    return render(request, 'app/gallery_waterfall.html')

def gallery_ecoparks(request):
    return render(request, 'app/gallery-ecopark.html')

def gallery_food_markets(request):
    return render(request, 'app/gallery_food_market.html')



class DestinationListView(LoginRequiredMixin, ListView):
    model = Destination
    template_name = 'app/destination_list.html'
    context_object_name = 'destinations'

    def get_queryset(self):
        q = self.request.GET.get('q', '')
        return Destination.objects.filter(name__icontains=q)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.request.GET.get('q', '')
        context['total_items'] = self.get_queryset().count()
        return context


class DestinationDetailView(DetailView):
    model = Destination
    context_object_name = 'destination'
    template_name = 'app/destination_detail.html'


class DestinationCreateView(LoginRequiredMixin, CreateView):
    model = Destination
    fields = ['category', 'region', 'name', 'location','image', 'description', 'history']
    template_name = 'app/destination_create.html'

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class DestinationUpdateView(LoginRequiredMixin, UpdateView):
    model = Destination
    fields = ['category', 'region', 'name', 'location', 'image','description', 'history']
    template_name = 'app/destination_update.html'


class DestinationDeleteView(LoginRequiredMixin, DeleteView):
    model = Destination
    template_name = 'app/destination_delete.html'
    success_url = reverse_lazy('destination_list')


class BlogPostDetailView(DetailView):
    model = BlogPost
    context_object_name = 'post'
    template_name = 'app/blogpost_detail.html'
