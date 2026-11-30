#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <random>
#include <string>
#include <vector>
using U = uint64_t;
using Pair = std::pair<int,int>;
struct Eq { U support; uint32_t label; };
struct Closure { bool refuted; int count; int score; };

struct Solver {
    int n,m;
    std::vector<Pair> edges;
    std::vector<U> stars;
    std::vector<std::vector<int>> automorphisms;
    std::vector<std::vector<int>> permPairs;
    std::vector<std::vector<std::vector<int>>> mapsTo;
    std::vector<int> pairMin;
    std::vector<int> pairIds;
    std::vector<U> pairMask;
    std::vector<Eq> eq;
    std::vector<uint32_t> stamp = std::vector<uint32_t>(65536,0);
    std::vector<uint32_t> seen = std::vector<uint32_t>(65536,0);
    uint32_t epoch = 0;
    std::array<uint64_t,9> checked{}, found{};
    std::array<int,9> maxSize{};
    bool nonincidentOnly;
    bool stopOnFind;
    int width;

    Solver(bool nonincident, bool stop, int requestedWidth) : nonincidentOnly(nonincident),
                                                               stopOnFind(stop), width(requestedWidth) {
        std::cin >> n >> m;
        stars.assign(n,0);
        for(int i=0;i<m;++i) {
            int u,v;
            std::cin>>u>>v;
            edges.emplace_back(u,v);
            stars[u]|=U(1)<<i;
            stars[v]|=U(1)<<i;
        }
        int g;
        std::cin>>g;
        automorphisms.assign(g,std::vector<int>(m));
        for(auto& p:automorphisms)for(int& i:p)std::cin>>i;
        permPairs.assign(g,std::vector<int>(m*m));
        mapsTo.assign(m*m,std::vector<std::vector<int>>(m*m));
        pairMin.assign(m*m,m*m);
        pairMask.assign(m*m,0);
        for(int a=0;a<m;++a)for(int b=a+1;b<m;++b){
            int id=a*m+b;
            auto [u,v]=edges[a];
            auto [x,y]=edges[b];
            if(!nonincidentOnly || (u!=x&&u!=y&&v!=x&&v!=y))pairIds.push_back(id);
            pairMask[id]=(U(1)<<a)|(U(1)<<b);
            for(int i=0;i<g;++i){
                int p=automorphisms[i][a],q=automorphisms[i][b];
                if(p>q)std::swap(p,q);
                int image=p*m+q;
                permPairs[i][id]=image;
                pairMin[id]=std::min(pairMin[id],image);
                mapsTo[id][image].push_back(i);
            }
        }
        eq.reserve(4096);
    }

    bool legal(int a,int b) const {
        if(a>b)std::swap(a,b);
        return std::binary_search(pairIds.begin(),pairIds.end(),a*m+b);
    }

    void add(U mask,uint32_t label){
        uint32_t p=(label*0x9e3779b9U)>>16;
        while(stamp[p]==epoch){
            if(seen[p]==label)return;
            p=(p+1)&65535;
        }
        stamp[p]=epoch;seen[p]=label;
        eq.push_back({mask,label});
    }

    Closure closure(const std::vector<int>& pairs, bool score=false){
        if(++epoch==0){std::fill(stamp.begin(),stamp.end(),0);++epoch;}
        eq.clear();
        for(int i=0;i<n;++i)add(stars[i],uint32_t(1)<<i);
        for(int i=0;i<(int)pairs.size();++i)
            add(pairMask[pairs[i]]|(U(1)<<(m+i)),uint32_t(1)<<(n+i));
        for(size_t i=0;i<eq.size();++i){
            const Eq a=eq[i];
            for(size_t j=0;j<i;++j){
                const Eq b=eq[j];
                if((a.support&b.support)==0 || __builtin_popcountll(a.support|b.support)>width+1) continue;
                U s=a.support^b.support;
                if(!s)return {true,static_cast<int>(eq.size()+1),10000000};
                add(s,a.label^b.label);
            }
        }
        int total=eq.size();
        if(score){
            int largest=0;
            for(auto [mask,label]:eq){
                int k=__builtin_popcount(label&((uint32_t(1)<<n)-1));
                largest=std::max(largest,k);
                if(k>3)total+=(k-3)*(k-3);
            }
            total+=8*largest;
        }
        return {false,static_cast<int>(eq.size()),total};
    }

    bool canonical(const std::vector<int>& pairs)const{
        int first=pairs[0];
        // A canonical image can beat this one only if its sorted first
        // pair matches ours or is smaller. The pair minima check excludes
        // the latter before this function is called.
        std::array<int,8> candidate;
        for(int p:pairs)for(int g:mapsTo[p][first]){
            int l=0;
            for(int q:pairs)candidate[l++]=permPairs[g][q];
            std::sort(candidate.begin(),candidate.begin()+l);
            if(std::lexicographical_compare(candidate.begin(),candidate.begin()+l,
                                            pairs.begin(),pairs.end()))return false;
        }
        return true;
    }

    void show(const std::vector<int>& pairs,int equations) const{
        std::cout<<"WITNESS "<<pairs.size()<<" eq "<<equations<<" pairs ";
        for(int p:pairs)std::cout<<p/m<<","<<p%m<<" ";
        std::cout<<std::endl;
    }

    bool enumerate(int k,std::vector<int>& pairs,U used){
        if(!pairs.empty()){
            const int size=pairs.size();
            auto result=closure(pairs);
            ++checked[size];
            maxSize[size]=std::max(maxSize[size],result.count);
            if(result.refuted){
                ++found[size];
                if(found[size]<10)show(pairs,result.count);
                if(stopOnFind && size==k)return true;
            }
        }
        if((int)pairs.size()==k)return false;
        int lower=pairs.empty()?-1:pairs.back();
        auto it=std::upper_bound(pairIds.begin(),pairIds.end(),lower);
        for(;it!=pairIds.end();++it){
            int p=*it;
            if((pairMask[p]&used)!=0)continue;
            if(pairs.empty() && pairMin[p]!=p)continue;
            if(!pairs.empty() && pairMin[p]<pairs.front())continue;
            pairs.push_back(p);
            if(canonical(pairs) && enumerate(k,pairs,used|pairMask[p]))return true;
            pairs.pop_back();
        }
        return false;
    }

    std::vector<int> sorting(const std::vector<int>& permutation,int k)const{
        std::vector<int> result;
        for(int i=0;i<2*k;i+=2){
            auto [a,b]=std::minmax(permutation[i],permutation[i+1]);
            if(!legal(a,b))return {};
            result.push_back(a*m+b);
        }
        std::sort(result.begin(),result.end());
        return result;
    }

    void hill(int k,int trials,uint64_t seed){
        std::mt19937_64 rng(seed);
        std::vector<int> current(m);
        for(int i=0;i<m;++i)current[i]=i;
        int score=0,best=0,valid=0;
        for(int t=0;t<trials;++t){
            auto trial=current;
            std::vector<int> ids;
            if(t%250==0){
                do{std::shuffle(trial.begin(),trial.end(),rng);ids=sorting(trial,k);}while(ids.empty());
                score=0;
            }else{
                int swaps=1+(rng()%20==0?1+rng()%5:0);
                for(int j=0;j<swaps;++j)std::swap(trial[rng()%(2*k)],trial[rng()%m]);
                ids=sorting(trial,k);if(ids.empty())continue;
            }
            auto result=closure(ids,true);
            ++valid;
            if(result.refuted){show(ids,result.count);std::cout<<"attempt "<<t<<", valid "<<valid<<std::endl;return;}
            if(result.score>best){
                best=result.score;
                std::cout<<"best "<<t<<" score "<<best<<" eq "<<result.count<<std::endl;
            }
            if(result.score>=score||rng()%100==0){current=std::move(trial);score=result.score;}
        }
        std::cout<<"no witness among "<<valid<<" valid"<<std::endl;
    }
};

int main(int argc,char** argv){
    if (argc < 3) {
        std::cerr << "usage: search {all|first} budget [width] < graph.txt\n";
        return 1;
    }
    std::string action=argv[1];
    int k=std::stoi(argv[2]);
    int width = action != "hill" && argc > 3 ? std::stoi(argv[3]) : 4;
    if ((action != "all" && action != "first" && action != "hill") || k < 1 || k > 8
            || width < 3 || width > 7 || (action == "hill" && argc != 5)) {
        std::cerr << "invalid search mode, budget or width\n";
        return 1;
    }
    Solver solver(action=="hill",action=="first",width);
    if(action=="hill"){
        solver.hill(k,std::stoi(argv[3]),std::stoull(argv[4]));
    }else{
        std::vector<int> pairs;
        auto before=std::chrono::steady_clock::now();
        bool interrupted=solver.enumerate(k,pairs,0);
        for(int i=1;i<=k;++i)
            std::cout<<"k="<<i<<", orbits tested="<<solver.checked[i]<<", refuting="<<solver.found[i]
                     <<", max closure="<<solver.maxSize[i]<<std::endl;
        std::cout<<"exhausted="<<!interrupted<<", seconds="<<std::chrono::duration<double>(std::chrono::steady_clock::now()-before).count()<<std::endl;
    }
    return 0;
}
